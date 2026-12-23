function checkExam(arr1, arr2) {
  let score = 0;
  for (let i = 0; i < arr1.length; i++) {
    if (arr1[i] === arr2[i]) {
      score += 4;
    } else if (arr1[i] !== arr2[i] && arr2[i] !== '') {
      score -= 1;
    } 
  } 
  return score < 0 ? 0 : score;
}