/* 배열Array 의 메소드

    indexOf(v)  특정 항목(v)이 어디에 있는지 알아내기 (ES5)

    가령. 찾고자 하는 대상이 특정 조건의 object 이면.  어떻게 찾나?
    주어진 판별 함수를 매개변수로 주면
      findIndex(판별함수)  배열 인덱스를 리턴 (ES6)   
      find(판별함수) : 배열 원소 자체를 리턴  (ES6)

      위 판별함수(predicate)는 배열원소를 받아서 참/거짓 리턴

    indexOf(), findIndex(), find() 는 
        가장 '첫번째'로 찾은 것으로 리턴한다.

    Array.findIndex : https://developer.mozilla.org/ko/docs/Web/JavaScript/Reference/Global_Objects/Array/findIndex
    Array.find : https://developer.mozilla.org/ko/docs/Web/JavaScript/Reference/Global_Objects/Array/find
*/

//-----------------------------------------------
// indexOf(v)
let superheroes = ["아이언맨", "캡틴", "토르", "헐크"]
let index

index = superheroes.indexOf('토르');
console.log('index =', index);

index = superheroes.indexOf('한별'); //없으면 -1 리턴
console.log('index =', index);

//----------------------------------------------
// findIndex(함수)

let todos = [
  {
    id: 1,
    text: "자바스크립트 입문",
    done: true
  },
  {
    id: 2,
    text: "함수 배우기",
    done: true
  },
  {
    id: 3,
    text: "객체와 배열 배우기",
    done: true
  },
  {
    id: 4,
    text: "배열 내장함수 배우기",
    done: false
  }
];

// id값이 3인 것을
console.log(todos.indexOf(3)) // -1

// findIndex(판별함수) : 배열 인텍스 리턴
index = todos.findIndex(todo => todo.id === 3);
console.log(index, todos[index]);

//---------------------
// find(판별함수) : 배열 원소 자체(값)를 리턴

console.log(todos.find(todo => todo.id === 3));

// console.log("\n[프로그램 종료]", '\n'.repeat(20));

