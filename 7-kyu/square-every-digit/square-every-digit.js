function squareDigits(num){
  arr = num.toString().split('');
  new_arr = []
  for (let i = 0; i < arr.length; i++) {
    new_arr.push(Number(arr[i])**2);
  };
  return Number(new_arr.join(''));
}