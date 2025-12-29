const api_key = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiIwZDdlYmZiZTgwN2U3ZGVhNmZiNTJhMjdkNmU2OGVlNCIsIm5iZiI6MTc2MDkyODUxOS4wMjU5OTk4LCJzdWIiOiI2OGY1YTMwNzcwYWIzMzhlOTI4Zjg3NDYiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.UPEXGi5FyS9_n2HuzIf1QnMvmJsY03iDnWOjBE_le_U";
let movieRelease = '';
let selectDateDOM;
let selectTimeDOM;
const selSeat = new Set();
let movieObj = {};
let state = undefined;

function dateClickHandler(el) {
    if (el === selectDateDOM) {
        return;
    }

    selectDateDOM = el;
    selectTimeDOM = undefined;

    $('#reserveDate').children('.dateBox-release').removeClass('select');
    $(el).addClass('select');

    timeInit($(el).attr('data-date'));
    $('#reserveSeat').empty();
    nonMemberInfoInit();
}

function timeClickHandler(el) {
    if (el === selectTimeDOM) {
        return;
    }

    selectTimeDOM = el;
    $('#reserveTime').children('.timeBox').removeClass('select');
    $(el).addClass('select');

    seatInit();
    nonMemberInfoInit();
}

function seatClickHandler(el) {
    const val = $(el).attr('id');
    if (selSeat.has(val)) {
        $(el).removeClass('select');
        selSeat.delete(val)
    } else {
        $(el).addClass('select');
        selSeat.add(val)
    }

    selSeat.size > 0 ? $('#reserveNonMemberInfo').attr('hidden', false) : $('#reserveNonMemberInfo').attr('hidden', true);
}

function ratingToPercent(avg) {
    const score = ((+avg / 10) * 100);
    $('#ratingBar').css('width', score + '%');
    $('#ratingNum').html(avg + '점');
}

function toggleReadMore(contentId, buttonId, linesToShow = 2) {
    const $content = $('#' + contentId);
    const $button = $('#' + buttonId);

    // 요소가 존재하지 않으면 함수를 종료합니다.
    if ($content.length == 0 || $button.length == 0) {
        console.error("요소를 찾을 수 없습니다. ID를 확인해주세요.");
        return;
    }

    // 1. 계산된 한 줄의 높이(px)를 가져옵니다.
    let lineHeightPx;
    if (contentId == 'actorBox') {
        // lineHeightPx = parseFloat($('.card').outerHeight(true) + 2);
        // lineHeightPx = parseFloat($('.card').prop('scrollHeight') + 2);
        $('.card img').first().on('load', function() {
            lineHeightPx = $(this).parent().prop('scrollHeight');
            $content.css('max-height', (lineHeightPx * linesToShow) + 'px');
            const totalHeight = $content.prop('scrollHeight');

            if (totalHeight > (lineHeightPx * linesToShow)) {
            $button.show(); // 버튼을 보이게 함
            
            $button.on('click', function() {
                if ($('#actorBox').hasClass('expanded')) {
                    // 현재 확장 상태 -> 축소 (초기 높이로 되돌림)
                    $('#actorBox').css('max-height', (parseFloat($('.card').outerHeight(true) + 2) + 'px'));
                    $('#btnActorMore').text('더보기');
                    $('#actorBox').removeClass('expanded');
                } else {
                    // 현재 축소 상태 -> 확장 (전체 높이로 설정)
                    // max-height를 totalHeight로 설정하여 전체 내용을 보이게 합니다.
                    $('#actorBox').css('max-height', $('#actorBox').prop('scrollHeight') + 'px'); 
                    $('#btnActorMore').text('접기');
                    $('#actorBox').addClass('expanded'); // CSS max-height: none!important; 최종 적용
                }
            });
            } else {
                // 텍스트가 짧을 경우 (넘치지 않음)
                $button.hide(); // 버튼 숨김을 유지
                $content.css('max-height', 'none'); // 제한 없이 모두 보이게 함
            }
        });
    } else {
        lineHeightPx = parseFloat($content.css('line-height'));

        const maxAllowedHeight = lineHeightPx * linesToShow;
        $content.css('max-height', maxAllowedHeight + 'px');
        const totalHeight = $content.prop('scrollHeight');

        if (totalHeight > maxAllowedHeight) {
            $button.show(); // 버튼을 보이게 함
            
            $button.on('click', function() {
                if ($('#textContent').hasClass('expanded')) {
                    // 현재 확장 상태 -> 축소 (초기 높이로 되돌림)
                    $('#textContent').css('max-height', (parseFloat($content.css('line-height')) + 'px'));
                    $('#toggleButton').text('더보기');
                    $('#textContent').removeClass('expanded');
                } else {
                    // 현재 축소 상태 -> 확장 (전체 높이로 설정)
                    // max-height를 totalHeight로 설정하여 전체 내용을 보이게 합니다.
                    $('#textContent').css('max-height', $('#textContent').prop('scrollHeight') + 'px'); 
                    $('#toggleButton').text('접기');
                    $('#textContent').addClass('expanded'); // CSS max-height: none!important; 최종 적용
                }
            });
        } else {
            // 텍스트가 짧을 경우 (넘치지 않음)
            $button.hide(); // 버튼 숨김을 유지
            $content.css('max-height', 'none'); // 제한 없이 모두 보이게 함
        }
    }

    // lineHeightPx = parseFloat($content.css('line-height'));
    // 2. 설정된 줄 수(linesToShow)에 해당하는 최대 높이를 계산합니다.
    // const maxAllowedHeight = lineHeightPx * linesToShow;
    
    // 3. 텍스트 요소에 초기 최대 높이를 적용합니다.
    // $content.css('max-height', maxAllowedHeight + 'px');

    // 4. 텍스트 전체 내용의 높이(scrollHeight)를 가져옵니다.
    // const totalHeight = $content.prop('scrollHeight');

    
    // 5. 버튼 표시/숨김 로직
    // 전체 높이가 허용된 최대 높이보다 클 경우 (즉, 텍스트가 넘칠 경우)
}

function seatInit() {
    const $reserveSeat = $('#reserveSeat');
    let ascii = 65;
    let seatCount = 1;
    const result = [];
    const reserveDate = $(selectDateDOM).attr('data-date');
    const reserveTime = $(selectTimeDOM).attr('data-time');

    for (let i = 0; i < 5; i++) {
        result.push('<span class="seatGubun1">');
        for (let j = 0; j < 10; j++) {
            const check = state?.['reserveData']?.[reserveDate]?.[reserveTime]?.seat?.includes(String.fromCharCode(ascii + i) + seatCount);
            const newElement = `<span class='seat${check ? ' already' : ''}' id=${String.fromCharCode(ascii + i) + seatCount++} ${check ? '' : `onclick="seatClickHandler(this)"`}></span>`;
            result.push(newElement);
        }
        result.push('</span>');

        result.push('<span class="seatGubun2">');
        for (let c = 0; c < 10; c++) {
            const check = state?.['reserveData']?.[reserveDate]?.[reserveTime]?.seat?.includes(String.fromCharCode(ascii + i) + seatCount);
            const newElement = `<span class='seat${check ? ' already' : ''}' id=${String.fromCharCode(ascii + i) + seatCount++} ${check ? '' : `onclick="seatClickHandler(this)"`}></span>`;
            result.push(newElement);
        }
        result.push('</span>');
        result.push('<br>');
        seatCount = 1;
    }

    $reserveSeat.html(result.join('\n'));
}

function dateInit() {
    const day = ['일', '월', '화', '수', '목', '금', '토'];
    const closingDate = new Date(movieRelease);
    const releaseDate = new Date(movieRelease);
    closingDate.setDate(closingDate.getDate() + 40);
    closingDate.setHours(0, 0, 0, 0)
    const now = new Date();
    now.setHours(0, 0, 0, 0);
    const result = [];

    for (let i = 0; i < 5; i++) {
        const year = now.getFullYear();
        const month = (now.getMonth() + 1).toString().padStart(2, '0');
        const d = now.getDate().toString().padStart(2,'0');
        const strDate = `${year}-${month}-${d}`;
        
        if (now <= closingDate && now > releaseDate) {
            result.push(`
                <div data-date=${strDate} class="dateBox-release ${now.getDay() == 0 ? 'sun' : now.getDay() == 6 ? 'sat' : ''}" onclick="dateClickHandler(this)">
                    <div class="day">${day[now.getDay()]}</div>
                    <div class="date">${now.getDate()}</div>
                </div>
            `)        
        } else {
            result.push(`
                <div class="dateBox-closing ${now.getDay() == 0 ? 'sun' : now.getDay() == 6 ? 'sat' : ''}">
                    <div class="day">${day[now.getDay()]}</div>
                    <div class="date">${now.getDate()}</div>
                </div>
            `)  
        }
        now.setDate(now.getDate() + 1);
    }

    $('#reserveDate').html(result.join('\n'));
}

function timeInit(select) {
    const movieTime = ['9:00', '11:30', '14:00', '16:30', '19:00', "21:30"];
    const now = new Date();
    const selDate = new Date(select);
    const result = [];
    for (let i = 0; i < movieTime.length; i++) {
        if (now.getFullYear() === selDate.getFullYear() 
            && now.getMonth() === selDate.getMonth()
            && now.getDate() === selDate.getDate()) {
                selDate.setHours(movieTime[i].split(':')[0], movieTime[i].split(':')[1]);
                if (now < selDate) {
                    result.push(`
                        <div data-time=${movieTime[i]} class="card border-secondary mb-3 timeBox" style="max-width: 10rem;" onclick="timeClickHandler(this)">
                            <div class="card-header">${movieTime[i]}</div>
                            <div class="card-body text-secondary">
                                ${state != undefined ? `<h5 class="card-title">${state['reserveData']?.[select]?.[movieTime[i]]?.seatCount || 100} / ${state['reserveData']?.[select]?.[movieTime[i]]?.maxSeatCount || 100}석</h5>` : '<h5 class="card-title">100 / 100석</h5>'}
                            </div>
                        </div>
                    `);
                }
        } else {
            result.push(`
                <div data-time=${movieTime[i]} class="card border-secondary mb-3 timeBox" style="max-width: 10rem;" onclick="timeClickHandler(this)">
                    <div class="card-header">${movieTime[i]}</div>
                    <div class="card-body text-secondary">
                         ${state != undefined ? `<h5 class="card-title">${state['reserveData']?.[select]?.[movieTime[i]]?.seatCount || 100} / ${state['reserveData']?.[select]?.[movieTime[i]]?.maxSeatCount || 100}석</h5>` : '<h5 class="card-title">100 / 100석</h5>'}
                    </div>
                </div>
            `);
        }
    }

    $('#reserveTime').html(result.join('\n'));
    
}

function nonMemberInfoInit() {
    selSeat.clear();

    $('#reserveNonMemberInfo').attr('hidden', true)
}

$(document).ready(function() {
    function fetchMoiveDetail() {
        const params = new URLSearchParams(window.location.search);
        const movieId = params.get('movie_id')
        const url = `https://api.themoviedb.org/3/movie/${movieId}?append_to_response=credits,release_dates&language=ko-kr`;
        fetch(url, {
            method: 'GET',
            headers: {
                Authorization: 'Bearer ' + api_key,
                accept: 'application/json'
            }
        })
            .then(response => response.json())
            .then(jsonObj => setDetaildata(jsonObj));
    }

    function setDetaildata(jsonObj) {
        movieObj = jsonObj;
        const posterImgUrl = 'http://image.tmdb.org/t/p/w342';
        const actorImgUrl = 'http://image.tmdb.org/t/p/w185';
        const releaseData = jsonObj.release_dates.results.filter(d => d.iso_3166_1 == 'KR');
        $('#igmPoster').attr('src', posterImgUrl + jsonObj.poster_path)
        $('#title').html(jsonObj.title);
        $('#genres').html(jsonObj.genres.reduce((prev, cur) => prev.name + ', ' + cur.name) + " / " + jsonObj.runtime + '분')
        $('#certification').html('등급: ' + releaseData?.[0]?.release_dates?.[0]?.certification + '세이상관람가');

        const releaseDay = new Date(releaseData?.[0]?.release_dates?.[releaseData?.[0]?.release_dates.length - 1].release_date);
        const year = releaseDay.getFullYear();
        const month = (releaseDay.getMonth() + 1).toString().padStart(2, '0');
        const day = releaseDay.getDate().toString().padStart(2,'0');
        movieRelease = `${year}-${month}-${day}`;
        $('#release').html('개봉일: ' + `${year}-${month}-${day}`);
        ratingToPercent(jsonObj.vote_average.toFixed(1));
        $('#textContent').html(jsonObj.overview);
        toggleReadMore('textContent', 'toggleButton', 1);

        const actorResult = [];
        for (actor of jsonObj.credits.cast) {
            actorResult.push(`
                <div class="card" style="width: 12rem;">
                    <img src=${actorImgUrl + actor.profile_path} class="card-img-top">
                    <div class="card-body">
                        <h5 class="card-title">${actor.name}</h5>
                        <p class="card-text">${actor.character}</p>
                    </div>
                </div>
            `);
        }
        $('#actorBox').html(actorResult.join('\n'));
        toggleReadMore('actorBox', 'btnActorMore', 1);

        const preState = localStorage.getItem('movieState');
        if (preState != null && preState != 'null') {
            for (d of JSON.parse(preState)) {
                if (d.movieId == movieObj.id) {
                    state = d;
                    break;
                }
            }
        }

        dateInit();
    }

    $('#btnReserve').click(function () {
        const phon = $('#inputPhon').val();
        const name = $('#inputName').val().trim();
        const password = $('#inputPassword').val().trim();
        const re = /^[A-Za-z0-9!@#$%^&*]{4,}$/;
        const reserveDate = $(selectDateDOM).attr('data-date');
        const reserveTime = $(selectTimeDOM).attr('data-time');

        if (phon == '') {
            alert('전화번호를 입력해주세요.');
            return;
        }
        
        if (!(phon.length >= 10 && phon.length <= 11)) {
            alert('전화번호를 정확히 입력해주세요.');
            return;
        }

        if (name == '') {
            alert('이름을 입력해주세요.');
            return;
        }

        if (password == '') {
            alert('비밀번호를 입력해주세요.');
            return;
        }

        if (!re.test(password)) {
            alert('비밀번호는 4자리이상, 특수문자는 !@#$%^&*만 사용가능하며 공백, 한글 사용불가');
            return;
        }

        const movieReserve = localStorage.getItem('movieReserve');
        const movieState = localStorage.getItem('movieState');

        if (movieReserve == null || movieReserve == 'null') {
            const jsonObj = [{
                phonNum: phon,
                name: name,
                password: password,
                reserveMovie: [
                    {
                        movieId: movieObj.id,
                        movieTitle: movieObj.title,
                        reserveDate: reserveDate,
                        reserveTime: reserveTime,
                        seat: Array.from(selSeat),
                    }
                ],
            }];

            localStorage.setItem('movieReserve', JSON.stringify(jsonObj));

            
        } else {
            let data = undefined;
            const preReserve = JSON.parse(movieReserve)
            for (d of preReserve) {
                if (phon == d.phonNum && name == d.name && password == d.password) {
                    data = d;
                    break;
                }
            }

            if (data == undefined) {
                const jsonObj = {
                    phonNum: phon,
                    name: name,
                    password: password,
                    reserveMovie: [
                        {
                            movieId: movieObj.id,
                            movieTitle: movieObj.title,
                            reserveDate: reserveDate,
                            reserveTime: reserveTime,
                            seat: Array.from(selSeat),
                        },
                    ],
                };

                preReserve.push(jsonObj)
                localStorage.setItem('movieReserve', JSON.stringify(preReserve));
            } else {
                let checkD = false;
                for (d of data.reserveMovie) {
                    if (d.movieId == movieObj.id && d.reserveDate == reserveDate && d.reserveTime == reserveTime) {
                        d.seat = [...d.seat, ...Array.from(selSeat)];
                        checkD = true;
                        break;
                    }
                }

                if (!checkD) {
                    const reserveMovieObj = {
                        movieId: movieObj.id,
                        movieTitle: movieObj.title,
                        reserveDate: reserveDate,
                        reserveTime: reserveTime,
                        seat: Array.from(selSeat),
                    }

                    data.reserveMovie.push(reserveMovieObj);
                }

                localStorage.setItem('movieReserve', JSON.stringify(preReserve));
            }

        }

        if (movieState == null || movieState == 'null') {
            const jsonObj = [{
                movieId: movieObj.id,
                movieTitle: movieObj.title,
                reserveData: {
                    [reserveDate]: {
                        [reserveTime]: {
                            seat: Array.from(selSeat),
                            maxSeatCount: 100,
                            seatCount: 100 - selSeat.size
                        }
                    }
                },
            }];

            localStorage.setItem('movieState', JSON.stringify(jsonObj));
        } else {
            let data = undefined;
            const preState = JSON.parse(movieState);
            for (d of preState) {
                if (d.movieId == movieObj.id) {
                    data = d;
                    break;
                }
            }

            if (data == undefined) {
                const jsonObj = {
                    movieId: movieObj.id,
                    movieTitle: movieObj.title,
                    reserveData: {
                        [reserveDate]: {
                            [reserveTime]: {
                                seat: Array.from(selSeat),
                                maxSeatCount: 100,
                                seatCount: 100 - selSeat.size,
                            }
                        }
                    },
                };

                preState.push(jsonObj);
                localStorage.setItem('movieState', JSON.stringify(preState));
            } else {
                if (data['reserveData']?.[reserveDate]?.[reserveTime] == undefined) {
                    if (data['reserveData'][reserveDate] == undefined) {
                        data['reserveData'][reserveDate] = {};
                    }

                    if (data['reserveData'][reserveDate][reserveTime] == undefined) {
                        data['reserveData'][reserveDate][reserveTime] = {};
                    }

                    data['reserveData'][reserveDate][reserveTime] = {}
                    data['reserveData'][reserveDate][reserveTime].seat = Array.from(selSeat);
                    data['reserveData'][reserveDate][reserveTime].maxSeatCount = 100;
                    data['reserveData'][reserveDate][reserveTime].seatCount = 100 - selSeat.size;
                } else {
                    data['reserveData'][reserveDate][reserveTime].seat = [...data['reserveData'][reserveDate][reserveTime].seat, ...Array.from(selSeat)];
                    data['reserveData'][reserveDate][reserveTime].seatCount = 
                        data['reserveData'][reserveDate][reserveTime].seatCount - selSeat.size;
                }

                localStorage.setItem('movieState', JSON.stringify(preState));
            }
        }


        alert('예매 완료!');
        location.replace('./index.html');
    });

    $("#headerBar").click(function(){
        $("#hadeNav").slideToggle();
    });


    fetchMoiveDetail();
});