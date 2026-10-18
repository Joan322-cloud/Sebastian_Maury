import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        // NOMBRECLASE NOMBREOBJETO = NEW NOMBRECLASE();
        Persona persona1 = new Persona();
        persona1.peso = 80.5f;
        persona1.altura = 1.57f;
        persona1.estaCasado = false;
        persona1.estadoCivil = 'S';
        float resultado1 = persona1.calcularIMC();
        System.out.println("El IMC de la persona 1 es: " + resultado1);

        Persona persona2 = new Persona();
        persona2.peso = 55.7f;
        persona2.altura = 1.51f;
        persona2.estaCasado = true;
        persona2.estadoCivil = 'C';
        persona2.comer();
    }
}


