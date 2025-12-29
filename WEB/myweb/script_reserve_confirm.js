let phoneNum = '';
let reserveName = '';
let password = '';

function cancelClickHandler(el) {
    const elements = $(el).parent().siblings();
    const movieId = $(elements[0]).attr('data-id');
    const movieDate = $(elements[1]).html();
    const movieTime = $(elements[2]).html();
    const seat = $(elements[3]).html();

    const movieReserve = localStorage.getItem('movieReserve');
    const movieState = localStorage.getItem('movieState');

    let data = undefined;
    let reserveData = JSON.parse(movieReserve);
    let reserveDataIdx = -1;
    for (let i = 0; i < reserveData.length; i++ ) {
        if (reserveData[i].phonNum == phoneNum && reserveData[i].name == reserveName && reserveData[i].password == password) {
            data = reserveData[i];
            reserveDataIdx = i;
            break;
        }
    }

    for (let i = 0; i < data.reserveMovie.length; i++) {
        if (data.reserveMovie[i].movieId == movieId 
            && data.reserveMovie[i].reserveDate == movieDate 
            && data.reserveMovie[i].reserveTime == movieTime) {
            const idx = data.reserveMovie[i].seat.indexOf(seat)
            idx > -1 && data.reserveMovie[i].seat.splice(idx, 1);

            if (data.reserveMovie[i].seat.length == 0) {
                data.reserveMovie.splice(i, 1);
            }

            if (data.reserveMovie.length == 0) {
                reserveData.splice(reserveDataIdx, 1);
            }

            if (reserveData.length == 0) {
                reserveData = null;
            }
            break;
        }
    }

    let stateData = undefined;
    let reserveStateData = JSON.parse(movieState);
    let reserveStateDataIdx = -1;
    for (let i = 0; i < reserveStateData.length; i++ ) {
        if (reserveStateData[i].movieId == movieId) {
            stateData = reserveStateData[i];
            reserveStateDataIdx = i;
            break;
        }
    }

    if (stateData['reserveData'][movieDate][movieTime].seat.indexOf(seat) > -1) {
        const idx = stateData['reserveData'][movieDate][movieTime].seat.indexOf(seat);
        stateData['reserveData'][movieDate][movieTime].seat.splice(idx, 1);
        stateData['reserveData'][movieDate][movieTime].seatCount = stateData['reserveData'][movieDate][movieTime].seatCount + 1;

        if (stateData['reserveData'][movieDate][movieTime].seat.length == 0) {
            delete stateData['reserveData'][movieDate][movieTime]
        }

        if (Object.keys(stateData['reserveData'][movieDate]) == 0) {
            delete stateData['reserveData'][movieDate];
        }

        if (Object.keys(stateData['reserveData']) == 0) {
            delete reserveStateData.splice(reserveStateDataIdx, 1);
        }

        if (reserveStateData.length == 0) {
                reserveStateData = null;
            }
    }
    


    $(el).parent().parent().remove();

    if ($('.reserveTable tbody').children().length <= 1) {
        $('.reserveTable').remove();
    }

    localStorage.setItem('movieReserve', JSON.stringify(reserveData));
    localStorage.setItem('movieState', JSON.stringify(reserveStateData));

}

$(document).ready(function() {

    $('#btnReserve').click(function() {

        if ('' == $('#phoneNum').val().trim()) {
            alert('핸드폰 번호를 입력해주세요');
            return;
        }

        if ('' == $('#name').val().trim()) {
            alert('이름을 입력해주세요.');
            return;
        }

        if ('' == $('#password').val().trim()) {
            alert('비밀번호를 입력해주세요.')
            return;
        }

        const movieReserve = localStorage.getItem('movieReserve');

        if (movieReserve == null || movieReserve == 'null') {
            alert('예매 정보가 없습니다.');
            phoneNum = '';
            reserveName = '';
            password = '';
            $('#nonMemberReserveInfoBox').empty();           
        } else {
            let data = undefined;
            const reserveData = JSON.parse(movieReserve);
            const result = [];
            for (d of reserveData) {
                if (d.phonNum == $('#phoneNum').val().trim() && d.name == $('#name').val().trim() && d.password == $('#password').val().trim()) {
                    data = d;
                    break;
                }
            }

            if (data == undefined) {
                alert('예매 정보가 없습니다.');
                phoneNum = '';
                reserveName = '';
                password = '';
                $('#nonMemberReserveInfoBox').empty();
                return;
            } else {
                phoneNum = $('#phoneNum').val().trim();
                reserveName = $('#name').val().trim();
                password = $('#password').val().trim();
                result.push('<table class="reserveTable">');
                result.push("<tr><th>영화제목</th><th>날짜</th><th>시간</th><th>좌석</th></tr>");
                for (r of data.reserveMovie) {
                    for (s of r.seat) {
                        result.push(`
                            <tr >
                                <td data-id=${r.movieId}>${r.movieTitle}</td>	
                                <td>${r.reserveDate}</td>
                                <td>${r.reserveTime}</td>
                                <td>${s}</td>
                                <td><button onclick="cancelClickHandler(this)">예매취소</button></td>
                            </tr>
                        `);
                    }
                }
                result.push('</table>');

                $('#nonMemberReserveInfoBox').html(result.join('\n'));
            }
        }
    });

    $("#headerBar").click(function(){
        $("#hadeNav").slideToggle();
    });
});