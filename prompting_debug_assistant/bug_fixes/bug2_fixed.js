function filterActiveUsers(users) {
    const active = users.filter((user) => {
        if (user.isActive && user.age >= 18) {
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
