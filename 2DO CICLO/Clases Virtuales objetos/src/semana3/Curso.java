public class Curso {
    private Estudiante[] arregloEstudiantes = new Estudiante[20];
    private int indiceEstudianteActual = 0;

    public void matricularEstudiante(Estudiante nuevoEstudiante){
        if(indiceEstudianteActual < 20){
            arregloEstudiantes[indiceEstudianteActual] = nuevoEstudiante;
            indiceEstudianteActual = indiceEstudianteActual + 1;
        }else{
            System.out.println("El arreglo está lleno");
        }
    }
}
