using System;
using System.Diagnostics;

namespace SubarrayOptimization
{
    public static class Benchmark
    {
        // Генерирует детерминированный (по seed) массив случайных чисел в диапазоне [-1000, 1000].
        public static int[] GenerateRandomArray(int size, int seed = 42)
        {
            var random = new Random(seed);
            var array = new int[size];
            for (int i = 0; i < size; i++)
            {
                array[i] = random.Next(-1000, 1001);
            }
            return array;
        }

        public static double MeasureMilliseconds(Func<int[], long> algorithm, int[] array)
        {
            var stopwatch = Stopwatch.StartNew();
            algorithm(array);
            stopwatch.Stop();
            return stopwatch.Elapsed.TotalMilliseconds;
        }

        public static void PrintTableHeader()
        {
            Console.WriteLine($"{"N",10} | {"время, мс",12}");
            Console.WriteLine(new string('-', 25));
        }

        public static void PrintRow(int n, double milliseconds)
        {
            Console.WriteLine($"{n,10} | {milliseconds,12:F3}");
        }
    }
}
