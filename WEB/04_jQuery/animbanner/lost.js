(function() {
    // 바다
    const $waterFront = $('#water-front');
    const $waterBack = $('#water-back');


    (function loopSea() {
         $waterFront
            .animate({'bottom': '-65px', 'left': '-30px'}, 500)
            .animate({'bottom': '-60px', 'left': '-25px'}, 500)
        ;

        $waterBack
            .animate({ 'bottom' : '15px', 'left' : '-20px' }, 500)
            .animate({ 'bottom' : '10px', 'left' : '-25px' }, 500);

        $.when($waterFront, $waterBack).done(loopSea);
    })();

    // 구름
    const $cloud1 = $('#cloud-group-1');
    const $cloud2 = $('#cloud-group-2');

    (function loopCloud() {
        $cloud1
            .animate({left: -720}, 10000, 'linear')
            .animate({left: 0}, 0);
        $cloud2
            .animate({left: 0}, 10000, 'linear')
            .animate({left: 720}, 0, loopCloud);
    })();

    // 보트 & 타이틀 & 폼
    const $boat = $('#boat');
    const $questionMark = $('#question-mark');
    const $title1 = $('#title1');
    const $title2 = $('#title2');
    const $form = $('#form');

    $questionMark.css({opacity: 0});
    $boat.css({left: -220}); // 보트 시작 위치

    $title1.css({opacity: 0});
    $title2.css({opacity: 0});
    $form.css({left: 370})

    // boat
    // 방법1: animate()에 콜백
    /*
    $boat.animate({left: 20}, 2000, function() {
        loopBoat();
        $questionMark.delay(500).animate({opacity: 1}, 1000, function() {
            $title1.animate({opacity: 1}, 1000, function () {
                $title2.animate({opacity: 1}, 1000, function() {
                    $form.animate({left: 0}, 500);
                }); // end $title2
            }); // end $title1
        }); // end #questionMark
    }); // end $boat
    */

    // 방법2: .when() -> Promise 리턴 -> .then() / done() 사용
    /*
    $.when($boat.animate({left: 20}, 2000))
        .then(function() {
            loopBoat();
            return $.when($questionMark.delay(500).animate({opacity: 1}, 1000))
        })
        .then(function() {
            return $.when($title1.animate({opacity: 1}, 1000))
        })
        .then(function() {
            return $.when($title2.animate({opacity: 1}, 1000))
        })
        .then(function() {
            $form.animate({left: 0}, 500);
        })
    */

    // 방법3 : '단일 object' 애니메이션의 경우 .promise() 만으로도 Promise 리턴 가능.
    // 즉. $.when() 을 사용하지 않아도 된다.
    $boat.animate({left: 20}, 2000).promise()
        .then(function() {
            loopBoat();
            return $questionMark.delay(500).animate({opacity: 1}, 1000).promise();
        })
        .then(function() {
            return $title1.animate({opacity: 1}, 1000).promise();
        })
        .then(function() {
            return $title2.animate({opacity: 1}, 1000).promise();
        })
        .then(function() {
            $form.animate({left: 0}, 500);
        })

        // .then(), .done() 차이
        // done(func) : 성공 시 콜백함수 지정
        // then(success, fail) : 성공 시와 실패 시의 콜백함수 지정

    function loopBoat() {
        $boat
            .animate({bottom: 15}, 500)
            .animate({bottom: 25}, 500, loopBoat);
    }

})();