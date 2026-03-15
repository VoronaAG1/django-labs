$(document).ready(function() {
    $('.one-post').hover(
        function() {
            $(this).find('.one-post-shadow').animate({
                opacity: 0.2
            }, 300);
        },
        function() {
            $(this).find('.one-post-shadow').animate({
                opacity: 0
            }, 300);
        }
    );
});