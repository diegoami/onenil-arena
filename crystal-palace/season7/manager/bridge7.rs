use onenil_desktop::{application::Application, controller::Key::*, render::Renderer};
use std::path::Path;
fn main() {
    let root = Path::new(&std::env::var("ONENIL_ROOT").unwrap()).to_path_buf();
    let mut r = Renderer::new(&root.join(".cache/T51-font/PxPlus_IBM_VGA_8x16.ttf")).unwrap();
    let mut a = Application::new_with_league(
        root.clone().into(),
        Path::new("private/six/Palace.1-0").canonicalize().unwrap(),
        true,
        Some(root.join(".cache/One-Nil96/ENGL-95.DAT")),
    )
    .unwrap();
    for line in std::io::stdin().lines() {
        let line = line.unwrap();
        for (index, ch) in line.chars().enumerate() {
            if ch == '.' {
                if index % 32 == 0 {
                    a.update();
                }
                a.controller.tick();
                continue;
            }
            a.key(match ch {
                'j' => Char('r'),
                'k' => Char('R'),
                'u' => Up,
                'd' => Down,
                'l' => Left,
                'r' => Right,
                'e' => Enter,
                'x' => Escape,
                's' => Space,
                'i' => Insert,
                'h' => Char('h'),
                'c' => Char('c'),
                'v' => ShiftR,
                'b' => R,
                'f' => Char('f'),
                'a' => Home,
                'z' => End,
                't' => T,
                'y' => Y,
                'n' => N,
                '7' => F7,
                'p' => PageUp,
                'q' => PageDown,
                _ => continue,
            });
            a.update();
        }
        for _ in 0..30000 {
            a.update();
            if !a.week_playing() || format!("{:?}", a.controller.screen) != "Main" {
                break;
            }
            std::thread::sleep(std::time::Duration::from_millis(1));
        }
        r.draw(&a.controller);
        std::fs::write(
            "private/view.rgb",
            r.pixels
                .iter()
                .flat_map(|x| [(x >> 16) as u8, (x >> 8) as u8, *x as u8])
                .collect::<Vec<_>>(),
        )
        .unwrap();
        std::fs::write("private/view.txt", r.screen_text()).unwrap();
        let s = a.snapshot();
        println!(
            "{} {} {} {} {} {}|{} {}",
            s["screen"],
            s["wait"],
            s["asked"],
            s["menus"],
            s["squad_screen"],
            s["message"],
            s["watched"]["clock"],
            s["watched"]["shown"]
        );
    }
}
