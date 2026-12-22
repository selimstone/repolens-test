type User = {
    id: number;
    name: string;
};

function greet(user: User): string {
    return `Hello, ${user.name}!`;
}

console.log(greet({ id: 1, name: "RepoLens" }));
