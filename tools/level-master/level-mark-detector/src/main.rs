use level_mark_detector::page::{link, PageInput};
use level_mark_detector::{detect, Mark, Params};

const USAGE: &str = "usage:
  level-mark-detector <page.png|jpg> [opts]                       raw marks of one image
  level-mark-detector <page.png|jpg> --page N --name TEXT [--type T] [opts]   marks linked to the page name
  level-mark-detector --manifest pages.json [opts]                many pages: [{\"page\":1,\"image\":\"p1.png\",\"name\":\"...\",\"type\":\"...\"}]
opts: --threshold N  --min-side N  --max-side N";

fn die(msg: &str, code: i32) -> ! {
    eprintln!("{msg}");
    std::process::exit(code);
}

fn run_image(path: &str, p: &Params) -> (usize, usize, Vec<Mark>) {
    let img = match image::open(path) {
        Ok(i) => i.to_luma8(),
        Err(e) => die(&format!("cannot read image {path}: {e}"), 1),
    };
    let (w, h) = (img.width() as usize, img.height() as usize);
    (w, h, detect(img.as_raw(), w, h, p))
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if args.is_empty() || args[0] == "-h" || args[0] == "--help" {
        die(USAGE, 2);
    }
    let mut p = Params::default();
    let (mut image_path, mut manifest) = (None::<String>, None::<String>);
    let (mut page, mut name, mut ptype) = (None::<u32>, None::<String>, None::<String>);
    let mut i = 0;
    while i < args.len() {
        let a = args[i].as_str();
        if !a.starts_with("--") {
            if image_path.replace(a.to_string()).is_some() {
                die(USAGE, 2);
            }
            i += 1;
            continue;
        }
        let v = args.get(i + 1).unwrap_or_else(|| die(&format!("missing value for {a}"), 2));
        let num = || v.parse::<u32>().unwrap_or_else(|_| die(&format!("{a} needs a number"), 2));
        match a {
            "--threshold" => p.threshold = Some(num().min(255) as u8),
            "--min-side" => p.min_side = num(),
            "--max-side" => p.max_side = num(),
            "--page" => page = Some(num()),
            "--name" => name = Some(v.clone()),
            "--type" => ptype = Some(v.clone()),
            "--manifest" => manifest = Some(v.clone()),
            other => die(&format!("bad argument: {other}\n{USAGE}"), 2),
        }
        i += 2;
    }

    if let Some(mpath) = manifest {
        let text = std::fs::read_to_string(&mpath).unwrap_or_else(|e| die(&format!("cannot read manifest: {e}"), 1));
        let pages: Vec<PageInput> = serde_json::from_str(text.trim_start_matches('\u{feff}')).unwrap_or_else(|e| die(&format!("bad manifest: {e}"), 1));
        let base = std::path::Path::new(&mpath).parent().map(|d| d.to_path_buf()).unwrap_or_default();
        let results: Vec<_> = pages
            .iter()
            .map(|pg| {
                let path = base.join(&pg.image);
                let (_, _, marks) = run_image(&path.to_string_lossy(), &p);
                link(pg, marks)
            })
            .collect();
        println!("{}", serde_json::to_string_pretty(&serde_json::json!({ "pages": results })).unwrap());
        return;
    }

    let path = image_path.unwrap_or_else(|| die(USAGE, 2));
    let (w, h, marks) = run_image(&path, &p);
    if let (Some(pg), Some(nm)) = (page, name) {
        let input = PageInput { page: pg, image: path, name: nm, page_type: ptype };
        let r = link(&input, marks);
        println!("{}", serde_json::to_string_pretty(&serde_json::json!({ "image": { "width": w, "height": h }, "page": r })).unwrap());
    } else {
        println!("{}", serde_json::to_string_pretty(&serde_json::json!({ "image": { "width": w, "height": h }, "count": marks.len(), "marks": marks })).unwrap());
    }
}
