/*
    조건문 : Conditional Statements 에서

    거짓(Falsy) 으로 평가될때!
        false, 0, '', null, undefined, NaN   <-- 'Falsy 한 값'이라 한다

    참(Truthy) 으로 평가될때
        true, 37, 'Mark', {}, [], Infinity   <-- 'Truthy 한 값' 이라 한다

    https://developer.mozilla.org/ko/docs/Glossary/Truthy
    https://developer.mozilla.org/ko/docs/Glossary/Falsy

*/
function print(data){
    if(data)  // ← Truthy, Falsy 판정
        console.log(data, '-- Truthy 판정');
    else
        console.log(data, '-- Falsy 판정');
}

print(false);
print(0);
print(0.0);  // f
print('');
print(null);
print(undefined);
print(NaN);


console.log();


print(true);
print(37);
print(-37);  // 음수도 Truthy 다
print('Mark');
print(' ');
print({a: 10, b: 20})
print([10, 20, 30])
print({});
print([]);
print(Infinity);


console.log();


// Truthy, Falsy 판정 : => true/false 로 변환하기
let value = { a: 1 };


// 1. 삼항연산자 사용
let truthy = value ? true : false;
console.log(value, truthy);

// 2. !! 사용하면 가능!
truthy = !!value;
console.log(value, truthy);

console.log();
// -_-; 헐...
console.log(0 == "0");
console.log(0 == []);
console.log(Number([]));
console.log("0" == []);

console.log([] + []);
console.log(true + true);
console.log(true + true + true == 3);
console.log(true - true);
console.log(true == 1);
console.log(true === 1);

// console.log("\n[프로그램 종료]", '\n'.repeat(20));
