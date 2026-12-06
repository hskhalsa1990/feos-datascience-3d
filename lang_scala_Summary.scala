// UNTESTED here (no Scala). Run: scala Summary.scala data_pcsaft_numeric.csv
import scala.io.Source
object Summary extends App {
  val rows = Source.fromFile(args(0)).getLines().drop(1).filter(_.nonEmpty).map(_.split(",", -1)).toList
  val n = rows.size.toDouble
  println(s"n=${rows.size}")
  println(f"mean_molarweight=${rows.map(_(0).toDouble).sum / n}%.3f")
  println(f"mean_epsilon_k=${rows.map(_(3).toDouble).sum / n}%.3f")
  println(f"association_fraction=${rows.count(_(4) == "True") / n}%.3f")
}
