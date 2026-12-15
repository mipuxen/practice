/*         TASK F

##SHART:
Yagona string argumentga ega findDoublers nomli function tuzing.
Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo'lsa,
true yokida false natija qaytarsin.
MASALAN: findDoublers("hello"); natija true qaytadi.
Sababi ikki marotaba takrorlangan 'll' harfi mavjud! */

//Masalaning yechilishi:
//define
function findDoublers(string) {
  const result = new Set(string).size !== string.length;
  return result;
}

//call
console.log(findDoublers("hello")); // true
console.log(findDoublers("Bruce")); // false
console.log(findDoublers("MIT")); // false

/*  new Set() creates a new Set object from the string. 
A Set is a collection that can only hold unique values,
 so each value appears at most once. */

/*         TASK E 

##SHART:
Shunday function tuzing, u bitta string argumentni qabul qilib osha stringni teskari qilib return qilsin.
MASALAN: getReverse("hello") return qilsin "olleh" 

//Masalaning yechilishi:
//define
function getReverse(string) {
  const result = string.split("").reverse().join("");
  return `${string} so'zning teskarisi ${result}`;
}

//call
console.log(getReverse("hello"));
console.log(getReverse("TIM"));

*/
