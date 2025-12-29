const api_key = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiIwZDdlYmZiZTgwN2U3ZGVhNmZiNTJhMjdkNmU2OGVlNCIsIm5iZiI6MTc2MDkyODUxOS4wMjU5OTk4LCJzdWIiOiI2OGY1YTMwNzcwYWIzMzhlOTI4Zjg3NDYiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.UPEXGi5FyS9_n2HuzIf1QnMvmJsY03iDnWOjBE_le_U";
let currentBannerIndex = -1;

$(window).ready(function() {
    const swiper = new Swiper('.swiper', {
        spaceBetween: 10,
        // If we need pagination
        pagination: {
            el: '.swiper-pagination',
        },

        // Navigation arrows
        navigation: {
            nextEl: '.swiper-button-next',
            prevEl: '.swiper-button-prev',
        },

        centeredSlides: true,
        slideToClickedSlide : true,
        slidesPerView: 1,
        effect : 'coverflow',
        coverflowEffect: {
            rotate: 10,
            slideShadows: true,
            modifier: -1,
        },
        autoHeight: false,
        breakpoints: {
            768: {
                slidesPerView: 2,
                spaceBetween: 20,
            }
        },
    });


    

    function fetchUpcomingList() {
        const url = 'https://api.themoviedb.org/3/movie/upcoming?language=ko&page=1&region=KR';
        fetch(url, {
            method: 'GET',
            headers: {
                Authorization: 'Bearer ' + api_key,
                accept: 'application/json'
            }
        })
            .then(response => response.json())
            .then(jsonObj => setUpcomingList(jsonObj));
    }

    function fetchNowPlaying() {
        const url = 'https://api.themoviedb.org/3/movie/now_playing?language=ko&page=1&region=KR';
        fetch(url, {
            method: 'GET',
            headers: {
                Authorization: 'Bearer ' + api_key,
                accept: 'application/json'
            }
        })
            .then(response => response.json())
            .then(jsonObj => setNowPlayingList(jsonObj));
    }

    function setUpcomingList(jsonObj) {
        const bannerimgUrl = 'http://image.tmdb.org/t/p/original';
        const $banner = $('#slideBanner')
        const result = [];

        if (jsonObj.results.length > 3) {
            let nextIndex = 0;
            let now = new Date();
            for (let i = 0; i < 3; i++) {

                if (now > new Date(jsonObj.results[nextIndex].release_date)) {
                    nextIndex++;
                    i--;
                    continue;
                }
                result.push(`
                    <div class="slide-item">
                        <img class="bannerImg" src=${bannerimgUrl + jsonObj.results[nextIndex].backdrop_path} alt="배너 1">

                        <div class="bannerContent">
                            <h3 style="color: white;">개봉예정!</h3>
                            <p style="color: white; font-weight: bold;">${jsonObj.results[nextIndex].title} ${jsonObj.results[nextIndex].release_date}</p>
                            
                        </div>
                    </div>   
            `   );
                nextIndex++;
            }
        }
        else {
            
            for (row of jsonObj.results) {
                if (now > new Date(row.release_date)) {
                    continue;
                }
                result.push(`
                    <div class="slide-item">
                        <img class="bannerImg" src=${bannerimgUrl + row.backdrop_path} alt="배너 1">

                        <div class="bannerContent">
                            <h3 style="color: white;">개봉예정!</h3>
                            <p style="color: white; font-weight: bold;">${row.title} ${row.release_date}</p>
                            
                        </div>
                    </div>    
                `);
            }
        }

        $banner.html(result.join('\n'));
    }

    function setNowPlayingList(jsonObj) {
        const posterImgUrl = 'http://image.tmdb.org/t/p/w342';
        const $nowPlaying = $('#slideNowPlaying');
        const result = [];
        for (row of jsonObj.results) {
            if (new Date(row.release_date) < new Date(jsonObj.dates.minimum) || new Date(row.release_date) > new Date()) {
                continue;
            }

            result.push(`
                <div class="swiper-slide" style="background-image: url(${posterImgUrl}${row.poster_path});" data-movie-id=${row.id}>
                </div>
            `);
        }

        $nowPlaying.html(result.join('\n'));
    }

    function bannerSlide(index, slideCount) {
        if (index >= slideCount) {
            index = 0
        }

        currentBannerIndex = index;

        $('#slideBanner').css('transform', `translateX(-${currentBannerIndex * 100}%`);
    }

    fetchUpcomingList();
    fetchNowPlaying();

    setInterval(() => {
        bannerSlide(currentBannerIndex + 1, 3);
    }, 3000);

    $('#btnReserve').click(function() {

        if (!$(swiper.slides[swiper.activeIndex]).attr('data-movie-id')) {
            alert('예매 오류!');
            return;
        }

        window.location.href= `./movie_reserve.html?movie_id=${$(swiper.slides[swiper.activeIndex]).attr('data-movie-id')}`
    });

    $("#headerBar").click(function(){
        $("#hadeNav").slideToggle();
    });
});