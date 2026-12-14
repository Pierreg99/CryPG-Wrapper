import crypg.KotlinWrapper
fun main() {
    check(KotlinWrapper.add(-42,2)==-40)
    try { KotlinWrapper.add(Int.MAX_VALUE,1) }
    catch (e: ArithmeticException) { println("Kotlin JNI smoke passed"); return }
    error("overflow accepted")
}
