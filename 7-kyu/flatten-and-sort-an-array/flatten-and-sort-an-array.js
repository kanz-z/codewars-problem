"use strict";
​
function flattenAndSort(arr) {
  let new_arr = []
  for (let i = 0; i < arr.length; i++) {
    new_arr.push(...arr[i])
  }
  return new_arr.sort((a, b) => a - b);
}