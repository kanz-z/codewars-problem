function findNb(m) {
  i = 1;
  while (m > 0) {
    m -= i ** 3
    i += 1
  }
  return (m === 0) ? i-1 : -1
}
​