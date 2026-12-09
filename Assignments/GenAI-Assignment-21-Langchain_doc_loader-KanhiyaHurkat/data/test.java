import java.util.Scanner;

public class StudentMarks {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        // Get student details
        System.out.print("Enter student name: ");
        String name = sc.nextLine();

        // Get marks
        System.out.print("Enter Maths marks: ");
        double maths = sc.nextDouble();

        System.out.print("Enter Science marks: ");
        double science = sc.nextDouble();

        System.out.print("Enter English marks: ");
        double english = sc.nextDouble();

        // Calculate total and percentage
        double total = maths + science + english;
        double percentage = total / 3;

        // Display result
        System.out.println("\n--- Student Result ---");
        System.out.println("Name: " + name);
        System.out.println("Total Marks: " + total);
        System.out.println("Percentage: " + percentage + "%");

        // Check grade
        if (percentage >= 90) {
            System.out.println("Grade: A");
        } else if (percentage >= 75) {
            System.out.println("Grade: B");
        } else if (percentage >= 50) {
            System.out.println("Grade: C");
        } else {
            System.out.println("Grade: Fail");
        }

        sc.close();
    }
}