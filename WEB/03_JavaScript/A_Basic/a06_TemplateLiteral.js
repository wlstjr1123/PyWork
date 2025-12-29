/*
    Template Literal 문법 (ES6 등장)
    ES6 에는 문자열 조합을
    편리하게 할수 있는 방법 제공
        '이전에는 Template String이라 불렸지만
        'ES2015 명세서 부터는 Template Literal 이라 부름
    
    backtick (`) 문자 사용한 문자열 포맷팅
        문자열 안에서 ${변수}
        문자열 안에서 ${값}
        ..

    공식]
        https://developer.mozilla.org/ko/docs/Web/JavaScript/Reference/Template_literals        

    이와같이 불리기도 한다]
        Template Literals
        Template Strings
        String Templates
        Back-Tics Syntax
*/

let x;
x = '두부';

console.log('Hello, ' + x + "!");
console.log(`Hello, ${x}!`);

// 리터럴내 줄바꿈도 가능
x = `동해물과 백두산이
마르고 닳도록
하느님이 보우하사
우리나라만세`;
console.log(x);

// -------------------------------------------------------------------
x = {name:'먼지', age:6};
console.log(x);
console.log('x =', x);
            // {key: 'value' } <-- console.log() 는 object '단독' 출력시 이쁘게 '출력'해준다
            //   절.대.로 toString() 의 결과값이 아닙니다.  (※ 파이썬의 __str__() 에 해당하는게 toString() )

// 모든 object 는 자신을 문자열로 표현하는 toString() 메소들를 제공.
// 기본적으로 object 의 toString() 결과값은 "[object Object]"
console.log('x = ' + x); // <- string 과의 덧셈시 toString()
console.log(`x = ${x}`); // template literal 에서 toString()





// console.log("\n[프로그램 종료]", '\n'.repeat(20));





























