function reverseWords(str) {
  baru = []
  for (const x of str.split(' ')) {
    baru.push(x.split('').reverse().join(''))
  }
  return baru.join(' ')
}