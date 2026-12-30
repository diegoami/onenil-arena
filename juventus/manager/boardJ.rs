use onenil_campaign::{exe::Exe, guest::Region, world::League};
use onenil_season::{machine::Machine, week::managers::expectation};
use std::sync::Arc;
fn main() {
    let l = League::load("ENGL-95.DAT").unwrap();
    let e = Arc::new(Exe::load("1-0.EXE").unwrap());
    for path in std::env::args().skip(1) {
        let w = Machine::load(e.clone(), l.clone(), std::fs::read(&path).unwrap())
            .unwrap()
            .world;
        let c = w.u8(Region::HumanClubs, 0) as usize;
        assert_eq!(c, 30);
        println!(
            "{} enabled={} held={} counter={} review={} skill={} expectation={}",
            path,
            w.u8(Region::State, 0xf3),
            w.u8(Region::State, 0x1b),
            w.u8(Region::State, 0x1c),
            w.u8(Region::State, 0x1d),
            w.u8(Region::Clubs62, 62 * (c - 1) + 0x36),
            expectation(&w, c).unwrap()
        );
    }
}
