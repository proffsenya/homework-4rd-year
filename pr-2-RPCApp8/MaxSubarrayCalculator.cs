using System;

namespace SubarrayOptimization
{
    public static class MaxSubarrayCalculator
    {
        // Исходный алгоритм (вариант 8): перебор всех подмассивов "в лоб".
        // Для каждой пары границ (i, j) сумма пересчитывается заново внутренним циклом k.
        // Сложность: O(n^3).
        public static long FindMaxSubarrayBruteForce(int[] arr)
        {
            long max = long.MinValue;
            for (int i = 0; i < arr.Length; i++)
            {
                for (int j = i; j < arr.Length; j++)
                {
                    long sum = 0;
                    for (int k = i; k <= j; k++)
                    {
                        sum += arr[k];
                    }
                    if (sum > max) max = sum;
                }
            }
            return max;
        }

        // Оптимизированный алгоритм Кадане: за один проход накапливает
        // максимальную сумму подмассива, заканчивающегося в текущей позиции.
        // Сложность: O(n).
        public static long FindMaxSubarrayKadane(int[] arr)
        {
            long maxEndingHere = arr[0];
            long maxSoFar = arr[0];

            for (int i = 1; i < arr.Length; i++)
            {
                maxEndingHere = Math.Max(arr[i], maxEndingHere + arr[i]);
                maxSoFar = Math.Max(maxSoFar, maxEndingHere);
            }

            return maxSoFar;
        }
    }
}
