
// Handle the simulated checkout
document.getElementById("checkout-form")
    .addEventListener("submit", function (event) {

        // Prevent the page from refreshing
        event.preventDefault();

        // Display the order confirmation
        alert("Order placed successfully!");
    });
