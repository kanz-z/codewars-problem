function sumOfMinimums(arr) {
  sum = 0;
  for (const x of arr) {
    sum += Math.min(...x)
  }
  return sum
}