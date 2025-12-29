/*********************************************
 * every(판별함수)  ES5 등장
 *   배열 안의 '모든' 요소가 주어진 판별 함수를 통과하는지 테스트
 * 
 *   판별함수의 리턴값은 Truthy / Falsy 를 리턴해야 한다
 * 
 *   판별함수의 매개변수 (element, index, array)
 * 
 *   리턴값은 true / false
 * https://developer.mozilla.org/ko/docs/Web/JavaScript/Reference/Global_Objects/Array/every
 */
console.log('[every]')
let arr1 = [1, 30, 39, 29, 10, 13];

console.log(arr1.every(value => value < 40));

// 배열의 모든 값들이 홀수입니까?
console.log(arr1.every(value => value % 2 == 1));

/**********************************************
 * 배열.some(판별함수)
 *  배열 안의 '어떤' 요소라도 주어진 판별 함수를 통과하는지 테스트
 * 
 *  판별함수의 리턴값은 Truthy / Falsy 를 리턴해야 한다
 * 
 *  판별함수의 매개변수 (element, index, array)
 * 
 *  리턴값은 true / false
 * 
 * ES5 소개
 * https://developer.mozilla.org/ko/docs/Web/JavaScript/Reference/Global_Objects/Array/some
 */
console.log('-'.repeat(20));
console.log('[some()]');
arr1 = [1, 2, 3, 4, 5];

// 배열값 중에 짝수가 있습니까?
console.log(arr1.some(value => value % 2 === 0));


console.log(arr1.some((value, i) => {
    console.log(`${i}]: ${value}`)
    return value % 2 === 0
}));

let fruits = ["apple", "banana", "mango", "guava"];

function checkAvailability(arr, searchValue) {
    return arr.some(value => value === searchValue);
}

console.log();
console.log(checkAvailability(fruits, 'kela'));
console.log(checkAvailability(fruits, 'banana'));


// console.log("\n[프로그램 종료]", '\n'.repeat(20));

