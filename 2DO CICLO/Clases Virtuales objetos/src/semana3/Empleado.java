public class Empleado {
    private String nombre;
    private int edad;

    public Empleado setEdad(int edad) {
        this.edad = edad;
        return this;
    }

    public Empleado setNombre(String nombre) {
        this.nombre = nombre;
        return this;
    }
}
