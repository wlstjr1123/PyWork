// &&, || 연산자에 대해 생각해보자

result = true && 'hello';
console.log(result);

result = 'hello' || 'byte';
console.log(result);

// 매개변수 검증시 SCE 활용
let getLength = function(s) {
    console.log(s.length);
}

getLength('대광오빠');
// getLength(null);


getLength = function(s) {
    s && console.log(s.length);
}


/**
   * Nullish coalescing operator (??)
   * https://developer.mozilla.org/ko/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing
   *
   * nullish 란?  => null 혹은 undefined
   *
   *   ES2020 에 소개
   */

result = 10 ?? 20;
console.log(result);

result = null ?? 20;
console.log(result);

result = undefined ?? 44;
console.log(result);

result = '바칸별';
result ??= 'default';
console.log(result);

result = null;
result ??= 'default';
console.log(result);

getName = function(animal) {
    const name = animal && animal.name;
    return name ?? "이름이 없는 동물";
}

console.log(getName({name: '모카'}));
console.log(getName(null));
console.log(getName(undefined));
console.log(getName({age: 7}));

// console.log("\n[프로그램 종료]", '\n'.repeat(20));



























