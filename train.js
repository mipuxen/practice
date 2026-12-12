/*         TASK E 

##SHART:
Shunday function tuzing, u bitta string argumentni qabul qilib osha stringni teskari qilib return qilsin.
MASALAN: getReverse("hello") return qilsin "olleh" */

//Masalaning yechilishi:
//define
function getReverse(string) {
  const result = string.split("").reverse().join("");
  return `${string} so'zning teskarisi ${result}`;
}

//call
console.log(getReverse("hello"));
console.log(getReverse("TIM"));
