function sortPricesAscending(prices) {
    // Bug: Array.prototype.sort() converts elements to strings by default
    // and sorts lexicographically instead of numerically.
    return prices.sort();
}

function getTotalCost(prices, taxRate) {
    // Bug: Strings from form/API inputs are concatenated instead of added numerically
    let subtotal = 0;
    for (let i = 0; i < prices.length; i++) {
        subtotal += prices[i];
    }
    return subtotal * (1 + taxRate);
}

const itemPrices = [100, 20, "5", 150, 3];
console.log("Sorted:", sortPricesAscending([...itemPrices]));
console.log("Total with 10% tax:", getTotalCost(itemPrices, 0.1));
