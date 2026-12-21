function XO(str) {
  o = 0;
  x = 0;
  for (const i of str) {
    (i.toLowerCase() == 'o') ? o += 1 : (i.toLowerCase() == 'x') ? x += 1 : null;
  }
  return x === o;
}