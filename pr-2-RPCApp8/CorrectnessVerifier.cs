using System;

namespace SubarrayOptimization
{
    public static class CorrectnessVerifier
    {
        // Сверяет старый (brute force) и новый (Кадане) алгоритмы на наборе тестовых
        // случаев, чтобы убедиться, что оптимизация не изменила результат.
        public static bool RunAllChecks()
        {
            var cases = new (string Name, int[] Array, long Expected)[]
            {
                ("пример из задания", new[] { -2, 1, -3, 4, -1, 2, 1, -5, 4 }, 6),
                ("все отрицательные", new[] { -1, -2, -3, -4 }, -1),
                ("все положительные", new[] { 1, 2, 3, 4 }, 10),
                ("один элемент", new[] { 5 }, 5),
                ("с нулями", new[] { 0, -1, 0, 2, 0, -3, 0 }, 2),
                ("чередование знаков", new[] { 3, -2, 5, -1, 6, -7, 2 }, 11),
            };

            bool allPassed = true;

            foreach (var testCase in cases)
            {
                long bruteForceResult = MaxSubarrayCalculator.FindMaxSubarrayBruteForce(testCase.Array);
                long kadaneResult = MaxSubarrayCalculator.FindMaxSubarrayKadane(testCase.Array);

                bool passed = bruteForceResult == testCase.Expected && kadaneResult == testCase.Expected;
                allPassed &= passed;

                Console.WriteLine(
                    $"[{(passed ? "OK " : "FAIL")}] {testCase.Name,-24} ожидание={testCase.Expected,4} " +
                    $"brute={bruteForceResult,4} kadane={kadaneResult,4}");
            }

            return allPassed;
        }
    }
}
