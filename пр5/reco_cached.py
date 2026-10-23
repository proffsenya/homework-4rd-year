import time
from collections import OrderedDict
from functools import lru_cache
from typing import Callable, Dict, List, Optional, Tuple

from variant_8 import RecoService

Recommendation = List[Tuple[int, float]]


class AlgorithmicRecoService(RecoService):
    """Без кэша: убран бесполезный внутренний цикл `s += 0.0` (результат
    бит-в-бит тот же, порядок суммирования сохранён)."""

    def score_item(self, profile: List[float], item_id: int) -> float:
        feat = self.item_features[item_id]
        s = 0.0
        for a, b in zip(profile, feat):
            s += a * b
        return s


class ProfileLruRecoService(RecoService):
    """Стратегия 1: functools.lru_cache на user_profile.

    Ключ:       (user_id, version[user_id])
    Значение:   профиль пользователя (кортеж из 20 float)
    Вытеснение: LRU, maxsize
    Инвалидация: update_prefs увеличивает version[user_id] -> старые записи
                 становятся недостижимыми и постепенно вытесняются LRU.
    """

    def __init__(self, n_users: int = 200, n_items: int = 500, maxsize: int = 128):
        super().__init__(n_users, n_items)
        self._version: Dict[int, int] = {}
        self._cached_profile = lru_cache(maxsize=maxsize)(self._compute_profile)

    def _compute_profile(self, user_id: int, version: int) -> Tuple[float, ...]:
        return tuple(RecoService.user_profile(self, user_id))

    def user_profile(self, user_id: int) -> List[float]:
        return list(self._cached_profile(user_id, self._version.get(user_id, 0)))

    def update_prefs(self, user_id: int, new_prefs: List[float]) -> None:
        super().update_prefs(user_id, new_prefs)
        self._version[user_id] = self._version.get(user_id, 0) + 1

    def cache_info(self):
        return self._cached_profile.cache_info()


class ResultLruRecoService(RecoService):
    """Стратегия 2: ручной LRU-кэш готовых рекомендаций (OrderedDict).

    Ключ:       (user_id, k)
    Значение:   кортеж из k пар (item_id, score)
    Вытеснение: LRU по числу записей (max_entries) — явный лимит памяти.
    Инвалидация: update_prefs(user_id) удаляет все записи этого пользователя
                 (по индексу user_id -> множество ключей, за O(#ключей)).
    """

    def __init__(self, n_users: int = 200, n_items: int = 500, max_entries: int = 128):
        super().__init__(n_users, n_items)
        self.max_entries = max_entries
        self._cache: "OrderedDict[Tuple[int, int], Tuple[Tuple[int, float], ...]]" = OrderedDict()
        self._keys_by_user: Dict[int, set] = {}
        self.hits = 0
        self.misses = 0
        self.evictions = 0

    def recommend(self, user_id: int, k: int = 10) -> Recommendation:
        key = (user_id, k)
        cached = self._cache.get(key)
        if cached is not None:
            self._cache.move_to_end(key)
            self.hits += 1
            return list(cached)
        self.misses += 1
        result = super().recommend(user_id, k)
        self._put(key, tuple(result))
        return result

    def _put(self, key: Tuple[int, int], value: Tuple[Tuple[int, float], ...]) -> None:
        self._cache[key] = value
        self._keys_by_user.setdefault(key[0], set()).add(key)
        while len(self._cache) > self.max_entries:
            old_key = next(iter(self._cache))
            self._drop(old_key)
            self.evictions += 1

    def _drop(self, key: Tuple[int, int]) -> None:
        self._cache.pop(key, None)
        keys = self._keys_by_user.get(key[0])
        if keys is not None:
            keys.discard(key)

    def update_prefs(self, user_id: int, new_prefs: List[float]) -> None:
        super().update_prefs(user_id, new_prefs)
        for key in list(self._keys_by_user.get(user_id, ())):
            self._drop(key)

    def __len__(self) -> int:
        return len(self._cache)


class TtlResultRecoService(ResultLruRecoService):
    """Стратегия 3: LRU-кэш рекомендаций с TTL.

    Ключ/значение/вытеснение — как в стратегии 2, дополнительно запись
    считается протухшей через ttl секунд. Флаг invalidate_on_update:
      True  — TTL + явная инвалидация (всегда корректно);
      False — только TTL (допускает устаревшие ответы до ttl секунд).
    """

    def __init__(self, n_users: int = 200, n_items: int = 500, max_entries: int = 128,
                 ttl: float = 5.0, invalidate_on_update: bool = True,
                 clock: Callable[[], float] = time.monotonic):
        super().__init__(n_users, n_items, max_entries)
        self.ttl = ttl
        self.invalidate_on_update = invalidate_on_update
        self._clock = clock
        self._stored_at: Dict[Tuple[int, int], float] = {}
        self.expired = 0

    def recommend(self, user_id: int, k: int = 10) -> Recommendation:
        key = (user_id, k)
        stored = self._stored_at.get(key)
        if stored is not None and self._clock() - stored >= self.ttl:
            self._drop(key)
            self.expired += 1
        before = self.misses
        result = super().recommend(user_id, k)
        if self.misses != before:
            self._stored_at[key] = self._clock()
        return result

    def _drop(self, key: Tuple[int, int]) -> None:
        super()._drop(key)
        self._stored_at.pop(key, None)

    def update_prefs(self, user_id: int, new_prefs: List[float]) -> None:
        if self.invalidate_on_update:
            super().update_prefs(user_id, new_prefs)
        else:
            RecoService.update_prefs(self, user_id, new_prefs)


class CombinedRecoService(ResultLruRecoService):
    """Стратегия 4: алгоритмическая оптимизация score_item + LRU-кэш результатов.
    Кэш защищает от повторов, а промахи стоят в ~3 раза дешевле."""

    score_item = AlgorithmicRecoService.score_item


STRATEGIES = {
    "baseline": lambda nu, ni: RecoService(nu, ni),
    "algorithmic": lambda nu, ni: AlgorithmicRecoService(nu, ni),
    "profile_lru": lambda nu, ni: ProfileLruRecoService(nu, ni, maxsize=nu),
    "result_lru": lambda nu, ni: ResultLruRecoService(nu, ni, max_entries=nu),
    "result_ttl": lambda nu, ni: TtlResultRecoService(nu, ni, max_entries=nu, ttl=60.0),
    "combined": lambda nu, ni: CombinedRecoService(nu, ni, max_entries=nu),
}
