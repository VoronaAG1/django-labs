$(document).ready(function() {
    $('.header img').hover(
        function() {
            $(this).animate({
                width: '+=20px',
                height: '+=20px'
            }, 200);
        },
        function() {
            $(this).animate({
                width: '-=20px',
                height: '-=20px'
            }, 200);
        }
    );
});