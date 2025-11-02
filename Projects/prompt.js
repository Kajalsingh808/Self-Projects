let num = 25;

let userNum = prompt("Guess the game number");
while(userNum !=num) {
  userNum = prompt("You entered wrong number..! Guess again.");

}

console.log("Congratulations..! You entered the correct guess.");