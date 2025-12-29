/*
    JS의 자료형(data type) : https://www.w3schools.com/js/js_datatypes.asp
	
    타입
    https://www.w3schools.com/js/js_typeof.asp

        값을 갖고 있는 5개 타입
            number : 숫자 타입
            string : 문자열 타입
            boolean : 논리 타입 (true, false)        
            object : 객체 타입
            function : 함수 타입

        6가지 object 타입
            Object : 객체
            Array : 배열
            Date
            String 
            Number
            Boolean

        값을 갖고 있지 않은 타입 2가지
            undefined : 타입이 지정되지 않음
            null : 데이터가 없는 object

        
    JS 는 dynamic type 을 지원하는 언어다.
*/

console.log('-'.repeat(20));
console.log('[number, string, undefined]');
let x;
console.log('x =', x, typeof x);

x = 5;
console.log('x =', x, typeof x);

x = '모카';
console.log('x =', x, typeof x);

x = undefined;
console.log('x =', x, typeof x);

// 리터럴 (literal)
// 프로그램 코드안에 직접 작성하는 값 (이또한 데이터 타입 있다)

// JS 의 문자열 리터럴 은 홀따옴표 나 쌍따옴표로 감싼다
console.log('-'.repeat(20))
console.log('string (문자열)')
x = "JavaScript"
x = 'JavaScript'

console.log("It's alright");             // Single quote inside double quotes
console.log("He is called 'Johnny'");    // Single quotes inside double quotes
console.log('He is called "Johnny"');    // Double quotes inside single quotes

// JS 의 숫자타입(number)
console.log('-'.repeat(20))
console.log('number (숫자)')

console.log(34.00);   // 출력은 34 !  
console.log(34);      // 34

console.log();

x = "10" + 10;
console.log('x =', x, typeof x);

x = "10" * 10; // 100 number
console.log('x =', x, typeof x);

x = "10" - 10;
console.log('x =', x, typeof x);

x = "10" / 10;
console.log('x =', x, typeof x);

x = "10" > 2;
console.log('x =', x, typeof x);

x = "10" > "2"; // false 문자열 코드값 비교
console.log('x =', x, typeof x);

x = "a" * 10; // NaN number 타입
console.log('x =', x, typeof x);

x = 10 / 0; // Infinity number 타입
console.log('x =', x, typeof x);





/*
 * 배열 (array)
 * 
 * [ .. ]  bracket 으로 감싸고
 * 그 안에 배열 원소(item) 들이 콤마로 나열됨. 
 */
console.log('-'.repeat(20));
console.log('array (배열)');

x = [10, 20, 30];
console.log('x =', x, typeof x);
console.log(x[0]);
console.log(x[1]);
console.log(x[2]);
console.log(x[3]); // index 벗어나면 undefiend <- 에러 아님!
console.log(x.length); // 배열.length <- 배열 원소 개수


/*
 * 오브젝트, 객체 (object)
 * { .. }  curly brace 로 감싸고
 * name:value 쌍(property)이 콤마로 구분되어 나열됨.
 * name:value 쌍 을 object 의 property 라고 한다.
 */
console.log('-'.repeat(20))
console.log('[object (오브젝트)]')

박한별 = {firstName: "한별", 'lastName':"박", 삼촌:"최무선", 오빠:"강대광", 누나:"권지연"};
console.log('박한별 = ', 박한별, typeof(박한별));

// property name 을 사용하여 value 접근
console.log(박한별['firstName']); // 방법1
console.log(박한별.firstName); // 방법2 . <- JS 에선 'chaining 연산자' 라고 함.
console.log(박한별.삼촌);
console.log(박한별.오빠);
console.log(박한별.이모);

// null
x = null; // null object
console.log('x =', x, typeof x);

// undefined, NaN, null... <- 이런게 보인다면
// 네가 잘못한거야.



// console.log("\n[프로그램 종료]", '\n'.repeat(20));
































