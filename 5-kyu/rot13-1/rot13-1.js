function rot13(m){
    let rot = 13
    let hasil = ''
    for (const i of m) {
        let code = i.charCodeAt(0)
        if (code >= 65 && code <= 90) {
            hasil += String.fromCodePoint(65 + (code - 65 + rot) % 26)
        } else if (code >= 97 && code <= 122) {
            hasil += String.fromCodePoint(97 + (code - 97 + rot) % 26)
        } else {
            hasil += i
        }
      }
    return hasil
}