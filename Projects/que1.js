// prompt the user to enter thrie full name. generate a username for them based on the input. start username with @, followed by full name and ending with the length.

let username = prompt("Emter your full name..!")

console.log(username)

let id = "@" + username + username.length;

console.log(id)
