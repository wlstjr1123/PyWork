/******************************
 * 배열의 reduce : n개의 입력 => 1개의 출력 
 * reduce 함수는 잘 사용 할 줄 알면 정말 유용한 내장 함수입니다. 
 * 
 * reduce(callback함수)
 * reduce(callback함수, 초깃값)
 * 
 * reduce 함수를 누적계산결과'값'을 리턴한다
 * (previous, current) => 누적계산결과
 * (previous, current, index, array) => 누적계산결과
 *   - index: 현재 current 가 몇번째 인지 
 *   - array: 함수를 실행하는 배열 자신 
 * 
 * ES5 등장
 * https://developer.mozilla.org/ko/docs/Web/JavaScript/Reference/Global_Objects/Array/Reduce
 */

// 아래 주어진 배열에 대하여 '총합'을 구하기
let numbers = [1, 2, 3, 4, 5]
let result, sum

sum = numbers.reduce((prev, cur) => prev + cur);
console.log('sum =', sum);
// [1, 2, 3, 4, 5]
//   ↘↓
// [   3, 3, 4, 5]
//      ↘↓
// [      6, 4, 5]
//         ↘↓
// [        10, 5]
//            ↘↓
// [           15]

//초깃값(intializer) 사용
sum = numbers.reduce((prev, cur) => prev + cur, 0);
console.log('sum =', sum);
// [0, 1, 2, 3, 4, 5]   초깃값 0 부터 시작
//   ↘↓
// [   1, 2, 3, 4, 5]
//      ↘↓
// [      3, 3, 4, 5]
//         ↘↓
// [         6, 4, 5]
//            ↘↓
// [           10, 5]
//               ↘↓
// [              15]

console.log('-'.repeat(20))

// reduce 진행되는 중간과정 확인
sum = numbers.reduce((prev, cur, index, array) => {
    let result = prev + cur;
    console.log(`${index} : ${prev} + ${cur}`);

    return result;
}, 0);
console.log('sum =', sum);

// [1, 2, 3, 4, 5]  n개의 데이터로부터 x2배 한
// --> [ 2, 4, 6, 8, 10 ]

//------------------------------------------------
//  원래 reduce : n개 -> 1개
//  그러나 다음의 동작도 가능하다.

// 각각의 원소에 x 2을 한 배열 구하기
// [1, 2, 3, 4, 5]  n개의 데이터로부터
// --> [ 2, 4, 6, 8, 10 ]  라는 1개의 '배열' 데이터 생성
// (응? 이건 map 아닌가?)


result = numbers.reduce((prev, cur) => {
    prev.push(cur * 2);
    return prev;
}, []);
console.log(result);

result = numbers.reduce((prev, cur, index, array) => {
    console.log(`prev=${prev} cur=${cur} index=${index} array=${array}`);
    prev.push(cur * 2);
    return prev;
}, []);
console.log(result);

result = numbers.reduce((prev, cur) => prev.push(cur * 2) && prev, []);
console.log(result);

//----------------------------------------------------------
// filter 동작 을 reduce 로 만들어 보기
// [1, 2, 3, 4, 5]  에서 짝수만 걸러내기
//     ↓     ↓
// [   2,    4   ]
console.log();

result = numbers.reduce((prev, cur) => {
    if (cur % 2 == 0) {
        prev.push(cur);
    }
    return prev;
}, []);
console.log(result);

console.log('-'.repeat(20));
//-------------------------------------------------------
// reduce 응용
// 도전!
// 배열안의 알파벳은 각각 몇개가 있을까?
let alphabets = ["c", "a", "a", "b", "c", "a", "d", "e"];
// 결과 => { a: 3, b: 1, c: 2, d: 1, e: 1 }
// 힌트 alphabets.reduce() 사용;

{
    result = {};
    
    for (e of alphabets) {
        if (result[e]) {
            result[e]++; // 기존에 등장했었다면 +1 증가
        } else {
            result[e] = 1;
        }
    }

    console.log(result);
}

console.log();

// reduce 로 만들기
result = alphabets.reduce((prev, cur) => {
    if (prev[cur])
        prev[cur] += 1
    else
        prev[cur] = 1

    return prev
}, {});

console.log(result);

console.log();

// reduce 로 만들기
result = alphabets.reduce((prev, cur) => (prev[cur] ? prev[cur] += 1: prev[cur] = 1) && prev, {});

console.log(result);/**
 *  {}, c, a, a, b, c, a, d, e
 *    ↘ ↓  
 *   {c:1}, a, a, b, c, a, d, e
 *       ↘ ↓
 * {c:1, a:1}, a, b, c, a, d, e
 *          ↘ ↓
 *     {c:1, a:2}, b, c, a, d, e
 *               ↘ ↓
 *    {c:1, a:2, b:1}, c, a, d, e
 *                  ↘ ↓
 *       {c:2, a:2, b:1}, a, d, e
 *                      ↘ ↓
 *          {c:2, a:3, b:1}, d, e
 *                         ↘ ↓
 *          {c:2, a:3, b:1, d:1}, e
 *                             ↘ ↓
 *          {c:2, a:3, b:1, d:1, e:1}
 */


// reduce() 정말 쓸곳이 많~~~다!!


// ※ 이 즈음에서 문자열 연습문제를 reduce 로 도전해보는 것도 좋다
//  ex) 17_longestword, 19_lettercapital, 20_makestring, 24_uniqueInOrder


console.log('\n😒 key 오름차순 정렬');
Object.keys(result).sort().forEach(e => {
    console.log(`${e}: ${result[e]}`);
});

console.log(Object.entries(result));

console.log(Object.entries(result).sort((a, b) => {
    if(a[0] > b[0]) return 1;
    if (a[0] < b[0]) return -1;
    return 0;
}));

console.log('\n😒 key 내림차순 정렬');
console.log(Object.entries(result).sort((a, b) => {
    if(a[0] < b[0]) return 1;
    if (a[0] > b[0]) return -1;
    return 0;
}));

console.log('\n😒 value 오름차순 정렬');
console.log(Object.entries(result).sort((a, b) => {
    if(a[1] > b[1]) return 1;
    if (a[1] < b[1]) return -1;
    return 0;
}));

console.log('\n😒 value 내림차순 정렬');
console.log(Object.entries(result).sort((a, b) => {
    if(a[1] < b[1]) return 1;
    if (a[1] > b[1]) return -1;
    return 0;
}));

console.log('\n😒 value 내림차순 정렬');
console.log(Object.entries(result).sort((a, b) => 
    // {
    //     if(a[1] < b[1]) return 1;
    //     if (a[1] > b[1]) return -1;
    //     return 0;
    // }
    a[1] < b[1] ? 1 : a[1] > b[1] ? -1 : 0
));

// console.log("\n[프로그램 종료]", '\n'.repeat(20));




















