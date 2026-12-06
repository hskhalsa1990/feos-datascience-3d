// UNTESTED here (no Kotlin). Run: kotlinc Summary.kt -include-runtime -d s.jar && java -jar s.jar data_pcsaft_numeric.csv
import java.io.File

fun main(args: Array<String>) {
    val rows = File(args[0]).readLines().drop(1).filter { it.isNotBlank() }.map { it.split(",") }
    val n = rows.size.toDouble()
    println("n=${rows.size}")
    println("mean_molarweight=" + "%.3f".format(rows.sumOf { it[0].toDouble() } / n))
    println("mean_epsilon_k=" + "%.3f".format(rows.sumOf { it[3].toDouble() } / n))
    println("association_fraction=" + "%.3f".format(rows.count { it[4] == "True" } / n))
}
