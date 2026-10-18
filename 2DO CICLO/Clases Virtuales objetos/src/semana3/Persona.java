public class Persona {
    private String nombre;
    private int edad;
    private float altura;
    private String dni;

    public Persona(String nombre, int edad){
        this(nombre,edad,10.0f,"Sin dni");
    }
    public Persona(String nombre, int edad, float altura, String dni){
        this.nombre = nombre;
        this.edad = edad;
        this.dni = dni;
        this.altura = altura;
    }
    public Persona(String nombre, int edad, float altura){
        this(nombre, edad, altura, "Sin dni");
    }

    public Persona(int edad){
        this("Sin nombre", edad, 10.0f, "Sin dni");
    }

    public void setEdad(int edad) {
        this.edad = edad;
    }
    public void setNombre(String nuevoNombre){
        this.nombre = nuevoNombre;
    }
    public void mostrarDatosPersona(){
        System.out.println(this.nombre);
        System.out.println(this.edad);
    }
}
