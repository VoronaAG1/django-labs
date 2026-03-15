$(document).ready(function() {
    var yPosition;
    var scrolled = 0;
    var $parallaxElements = $('.icons-for-parallax img');
    
    $(window).scroll(function() {
        scrolled = $(window).scrollTop();
        
        for (var i = 0; i < $parallaxElements.length; i++) {
            // Разная скорость для каждой иконки
            yPosition = scrolled * (0.1 + i * 0.1);
            $parallaxElements.eq(i).css({
                top: yPosition + 'px'
            });
        }
    });
});