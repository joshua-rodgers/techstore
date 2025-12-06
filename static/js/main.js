// TechMart - Main JavaScript

// Simple cart functionality (placeholder)
document.addEventListener('DOMContentLoaded', function() {
    console.log('TechMart loaded successfully');
});

// Search form validation
function validateSearch(event) {
    const searchInput = document.querySelector('input[name="q"]');
    if (searchInput && searchInput.value.trim() === '') {
        event.preventDefault();
        alert('Please enter a search term');
        return false;
    }
    return true;
}

// Add to cart (placeholder)
function addToCart(productId) {
    alert('Product added to cart! (Demo functionality)');
}
