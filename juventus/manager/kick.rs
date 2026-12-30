use onenil_campaign::{
    exe::Exe,
    world::{League, World},
};
use onenil_desktop::original_screen::*;
use onenil_season::{guest_rng, machine::Machine, new_game, week::menu};
use std::sync::Arc;
fn line(p: &Page, i: usize) -> String {
    (1..=80)
        .map(|j| character(p.at(i, j).0))
        .collect::<String>()
        .trim_end()
        .to_string()
}
fn show(p: Page) {
    for i in 1..=25 {
        println!("{}", line(&p, i))
    }
}
fn main() {
    let l = League::load("ENGL-95.DAT").unwrap();
    let e = Arc::new(Exe::load("1-0.EXE").unwrap());
    let c = (1..=176).find(|&i| l.club_name(i) == "Juventus").unwrap();
    let mut rng = guest_rng();
    let mut g = new_game::blank_world(l.clone())
        .unwrap()
        .with_exe(e.clone());
    let mut a = new_game::Answers::with_clocks((14, 37), (11, 19), vec![c]);
    a.names = vec![Some("A Codex".into())];
    new_game::build(&mut g, &mut rng, &a).unwrap();
    menu::return_to_menu(&mut g);
    let m = Machine::load(e.clone(), l.clone(), g.to_save_bytes()).unwrap();
    let w = World::new(m.world.to_save_bytes(), l.clone()).unwrap();
    println!(
        "{} {} {} {} {:?}",
        c,
        w.club_name(c),
        w.position(c),
        w.cash(),
        w.next_fixture(c)
    );
    show(main_menu(&e, &w, "Juve", 1, 3).unwrap());
    let mut f = std::fs::File::create_new(std::env::args().nth(1).unwrap()).unwrap();
    std::io::Write::write_all(&mut f, &m.world.to_save_bytes()).unwrap();
}
