//! Stay alive at the exact installed path until the parent releases stdin.
use std::io::{self, Write};

fn main() {
    io::stdout().write_all(b"R").unwrap();
    io::stdout().flush().unwrap();
    io::stdin().read_line(&mut String::new()).unwrap();
}
