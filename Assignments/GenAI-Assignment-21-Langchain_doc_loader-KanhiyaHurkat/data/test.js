// Student Marks Calculator

console.log("Welcome to Student Marks Calculator!");

// Student details
let name = prompt("Enter student name:");

// Get marks
let maths = Number(prompt("Enter Maths marks:"));
let science = Number(prompt("Enter Science marks:"));
let english = Number(prompt("Enter English marks:"));

// Calculate total and percentage
let total = maths + science + english;
let percentage = total / 3;

// Display results
console.log("----- Student Result -----");
console.log("Name:", name);
console.log("Total Marks:", total);
console.log("Percentage:", percentage.toFixed(2) + "%");

// Check grade
if (percentage >= 90) {
    console.log("Grade: A");
} else if (percentage >= 75) {
    console.log("Grade: B");
} else if (percentage >= 50) {
    console.log("Grade: C");
} else {
    console.log("Grade: Fail");
}