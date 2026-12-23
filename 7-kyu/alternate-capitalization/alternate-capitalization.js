function capitalize(s){
  let first = s.length > 0 ? s[0].toUpperCase() : '';
  let second = s.length > 0 ? s[0] : '';
  for (let i = 1; i < s.length; i++) {
    if (i % 2 === 0) {
      first += s[i].toUpperCase();
      second += s[i];
    } else {
      first += s[i];
      second += s[i].toUpperCase();
    }
  }
  return [first, second]
};