document.addEventListener('DOMContentLoaded', function() {
    // Star rating interaction
    const starInputs = document.querySelectorAll('.star-rating input');
    starInputs.forEach(input => {
        input.addEventListener('change', function() {
            const rating = this.value;
            // You could add visual feedback here
        });
    });

    // Mobile menu toggle would go here if needed
});