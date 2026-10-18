import java.util.Scanner;

public class Main {
    public static void main(String[] args) {


        System.out.println(Profesor.totalSueldos);
        Profesor profesor1 = new Profesor("Tenedero", 500);

        System.out.println(Profesor.totalSueldos);

        Profesor profesor2 = new Profesor("Quasimodo", 1700);


        System.out.println(Profesor.totalSueldos);

        Profesor profesor3 = new Profesor("Pepito", 300);

        System.out.println(Profesor.totalSueldos);

        System.out.println(profesor1.nombre);
        System.out.println(profesor2.nombre);

        Scanner scanner = new Scanner(System.in);
        Scanner scanner2 = new Scanner(System.in);

        //Math math = new Math();
        double valorPi = Math.min(20,30);
    }
}