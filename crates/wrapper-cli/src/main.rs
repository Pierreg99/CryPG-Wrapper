use wrapper_core::{checked_add, dispatch, generate, Echo, Policy, TARGETS};
fn run(args: &[String]) -> Result<(), Box<dyn std::error::Error>> {
    match args {
        [cmd] if cmd == "targets" => {
            for target in TARGETS { println!("{target}"); }
        }
        [cmd, target] if cmd == "generate" => print!("{}", generate(target)?),
        [cmd, a, b] if cmd == "add" => println!("{}", checked_add(a.parse()?, b.parse()?)?),
        [cmd, input] if cmd == "echo" => {
            let mut p = Policy { remaining_units: 1, ..Policy::default() };
            println!("{}", dispatch(&Echo, &mut p, input)?);
        }
        [cmd] if cmd == "benchmark" => {
            let start = std::time::Instant::now();
            let mut checksum = 0i64;
            for i in 0..100_000 {
                checksum += i64::from(checked_add(std::hint::black_box(i), 1)?);
            }
            println!("iterations=100000 elapsed_ns={} checksum={checksum}", start.elapsed().as_nanos());
        }
        _ => return Err("usage: crypg-wrap targets | generate <c|cpp|python> | add <a> <b> | echo <text> | benchmark".into()),
    }
    Ok(())
}
fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if let Err(e) = run(&args) {
        eprintln!("{e}");
        std::process::exit(2);
    }
}
