public class Profesor {
    public String nombre;
    public float sueldo;

    public static int cantidadDocentes;
    public static float totalSueldos;
    public Profesor(String nombre, float sueldo){
        this.nombre = nombre;
        this.sueldo = sueldo;
        cantidadDocentes = cantidadDocentes + 1;
        totalSueldos = totalSueldos + sueldo;
    }
}
