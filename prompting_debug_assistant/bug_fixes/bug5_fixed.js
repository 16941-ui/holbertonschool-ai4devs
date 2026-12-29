function sortPricesAscending(prices) {
    return prices.map(Number).sort((a, b) => a - b);
}

function getTotalCost(prices, taxRate) {
    let subtotal = 0;
    for (let i = 0; i < prices.length; i++) {
        subtotal += Number(prices[i]);
    }
    return Math.round(subtotal * (1 + taxRate) * 100) / 100;
}

const itemPrices = [100, 20, "5", 150, 3];
console.log("Sorted:", sortPricesAscending([...itemPrices]));
console.log("Total with 10% tax:", getTotalCost(itemPrices, 0.1));
