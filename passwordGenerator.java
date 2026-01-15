import java.util.Scanner;
import java.util.InputMismatchException;
import java.security.SecureRandom;

public class passwordGenerator {

    public static String generatePassword() {
        return generatePassword(8);
    }

    public static String generatePassword(int lenOfPassword) {

        if (lenOfPassword < 0) throw new IndexOutOfBoundsException();

        final String allString = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-_+={}[]|\\:;\"'<,>.?";

        StringBuilder finalPassword = new StringBuilder();
        SecureRandom random = new SecureRandom();

        while (lenOfPassword > 0) {
            int randomInt = random.nextInt(allString.length());
            finalPassword.append(allString.charAt(randomInt));
            lenOfPassword--;
        }
        
        return finalPassword.toString();
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // Test Code Here:
        try {
            System.out.print("Choose an ideal length for your password: ");
            int lenOfPassword = scanner.nextInt();

            if (lenOfPassword == 0) System.out.println(generatePassword());
            
            else System.out.println(generatePassword(lenOfPassword));
            
        } catch (IndexOutOfBoundsException e) {
            System.out.println("The length of the password cannot be negative!");
        
        } catch (InputMismatchException e) {
            System.out.println("The length must be an Integer!");

        } finally { 
            scanner.close();
        }
    }
}