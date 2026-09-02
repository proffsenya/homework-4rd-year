using System;

namespace SubarrayOptimization
{
    class Program
    {
        static void Main()
        {
            // Прогрев JIT, чтобы первые реальные замеры не включали компиляцию методов.
            var warmupArray = Benchmark.GenerateRandomArray(50);
            MaxSubarrayCalculator.FindMaxSubarrayBruteForce(warmupArray);
            MaxSubarrayCalculator.FindMaxSubarrayKadane(warmupArray);

            Console.WriteLine("=== Пример из исходного задания ===");
            int[] sample = { -2, 1, -3, 4, -1, 2, 1, -5, 4 };
            Console.WriteLine("Максимальная сумма подмассива (brute force): " + MaxSubarrayCalculator.FindMaxSubarrayBruteForce(sample));
            Console.WriteLine("Максимальная сумма подмассива (Кадане):      " + MaxSubarrayCalculator.FindMaxSubarrayKadane(sample));

            Console.WriteLine("\n=== Проверка корректности (brute force vs Кадане) ===");
            bool allPassed = CorrectnessVerifier.RunAllChecks();
            Console.WriteLine(allPassed
                ? "Все тесты пройдены, результаты алгоритмов совпадают."
                : "ЕСТЬ РАСХОЖДЕНИЯ — оптимизация нарушила корректность!");

            Console.WriteLine("\n=== Замер: старый алгоритм O(n^3), brute force ===");
            int[] bruteForceSizes = { 100, 200, 400, 800 };
            Benchmark.PrintTableHeader();
            foreach (int n in bruteForceSizes)
            {
                int[] array = Benchmark.GenerateRandomArray(n);
                double ms = Benchmark.MeasureMilliseconds(MaxSubarrayCalculator.FindMaxSubarrayBruteForce, array);
                Benchmark.PrintRow(n, ms);
            }

            Console.WriteLine("\n=== Замер: новый алгоритм O(n), Кадане ===");
            int[] kadaneSizes = { 100, 1000, 5000, 50000, 200000 };
            Benchmark.PrintTableHeader();
            foreach (int n in kadaneSizes)
            {
                int[] array = Benchmark.GenerateRandomArray(n);
                double ms = Benchmark.MeasureMilliseconds(MaxSubarrayCalculator.FindMaxSubarrayKadane, array);
                Benchmark.PrintRow(n, ms);
            }

            Console.WriteLine("\n=== Прямое сравнение на одинаковых N ===");
            int[] commonSizes = { 100, 200, 400, 800 };
            Console.WriteLine($"{"N",10} | {"brute, мс",12} | {"kadane, мс",12}");
            Console.WriteLine(new string('-', 40));
            foreach (int n in commonSizes)
            {
                int[] array = Benchmark.GenerateRandomArray(n);
                double bruteMs = Benchmark.MeasureMilliseconds(MaxSubarrayCalculator.FindMaxSubarrayBruteForce, array);
                double kadaneMs = Benchmark.MeasureMilliseconds(MaxSubarrayCalculator.FindMaxSubarrayKadane, array);
                Console.WriteLine($"{n,10} | {bruteMs,12:F3} | {kadaneMs,12:F3}");
            }
        }
    }
}
