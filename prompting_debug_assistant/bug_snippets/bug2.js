function filterActiveUsers(users) {
    // Bug: Missing closing parenthesis in the arrow function condition
    // and missing opening brace for the if statement
    const active = users.filter((user) => {
        if (user.isActive && user.age >= 18
            return true;
        }
        return false;
    });

    return active.map(u => u.name);
}

const userList = [
    { name: "Alice", isActive: true, age: 25 },
    { name: "Bob", isActive: false, age: 30 },
    { name: "Charlie", isActive: true, age: 16 }
];

console.log(filterActiveUsers(userList));
