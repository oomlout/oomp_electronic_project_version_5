"""Associate verified incoming CAD with an exact harvest or a vendor purchase banner."""
from functools import lru_cache
import re

from boards.definitions.working import read
from project_config import ROOT


@lru_cache(maxsize=1)
def harvest():
    products = {}
    for path in (ROOT/"config/harvested").glob("*/*.yaml"):
        row = read(path)
        key = str(row.get("provider","")).casefold(), str(row.get("product_id",""))
        products.setdefault(key, []).append(row)
    return products


def design_count(inspection):
    """A fabrication panel for one board isn't a second product."""
    total = inspection.get("board_file_count",0)
    excluded = inspection.get("excluded_boards",[])
    if (total==len(excluded)+1 and len(inspection.get("selected_boards",[]))==1
            and all(set(b.get("auxiliary_words",[])) & {"panel","panelized","panelised","production","fab","fabrication","stencil"}
                    for b in excluded)):
        return 1
    return total


def sparkfun_banner(intro, number, heading):
    link = r"\]\(https?://(?:www\.)?sparkfun\.com/products?/" + number + r"\)"
    caption = r"[^]\n]{1,140}\([A-Z]{2,5}-0*" + number + r"\)\*?"
    if re.search(r"\[" + caption + link,intro,re.I):
        return True
    # Older SparkFun READMEs put a picture and a caption inside a single link.
    featured = re.search(r"\[!\[[^\]\n]*\]\(https?://cdn\.sparkfun\.com/([^\s)]+)\)\s*"
                         r"(\*[^]\n]{1,160}\*)" + link,intro,re.I)
    if not featured:
        return False
    photo = re.match(r"0*(\d{3,6})[-_.]",featured[1].rsplit("/",1)[-1])
    if photo and int(photo[1])!=int(number):
        return False
    label = featured[2].strip("* ")
    return (bool(re.fullmatch(caption,label,re.I)) or
            (photo is not None and label.casefold()==heading.casefold()))


def evidence(data, text, board_count):
    owner = data["project_github_user"].casefold()
    if owner not in {"adafruit","sparkfun"}:
        return [], "unknown vendor", []
    pattern = rf"""https?://(?:www\.)?{owner}\.com/products?/([0-9]+)(?=[\s/#?"'<>)]|$)"""
    ids = sorted(set(re.findall(pattern, text, re.I)))
    if not ids:
        return [], "no product link", []
    matches = []
    for number in ids:
        for saved in harvest().get((owner,number), []):
            project = saved.get("project",{})
            version = project.get("version",{})
            if (saved.get("pcb_match",{}).get("status") == "accepted"
                    and project.get("github_user","").casefold() == owner
                    and project.get("github_repository","").casefold() == data["project_github_repository"].casefold()
                    and version.get("project_file_path") == data["project_file_path"]
                    and version.get("source_format","kicad") == data.get("project_source_format","kicad")
                    and version.get("git_ref") == data["project_git_ref"]):
                matches.append({k:saved[k] for k in ("provider","product_id","title","product_url","board_type")})
    if matches:
        return matches, "accepted harvest", ids
    if len(ids) != 1 or board_count != 1 or harvest().get((owner,ids[0])):
        return [], "review vendor links", ids
    number = ids[0]
    heading = text.lstrip("\ufeff \r\n").splitlines()[0].strip("# \t")
    heading = re.sub(r"(?i)\s+PCB$","",heading)
    intro = text[:650]
    if owner == "adafruit":
        banner = re.search(r"""(?is)<a\s+href=["']https?://(?:www\.)?adafruit\.com/products?/"""
                           + number + r'''["']\s*>[^<]*<img[^>]*>[\s\S]{0,100}?Click here to purchase''', intro)
        url = "https://www.adafruit.com/product/" + number
    else:
        banner = sparkfun_banner(intro,number,heading)
        url = "https://www.sparkfun.com/products/" + number
    if not banner or not re.fullmatch(r"""[\w \-.,()/+&:°'"–]{4,150}""", heading):
        return [], "review vendor links", ids
    return [dict(provider=owner,product_id=number,title=heading,product_url=url)], "vendor purchase banner", ids


def product_fields(data, folder, manifest, packet):
    if data.get("project_products") or "README.upstream.md" not in {f["path"] for f in manifest["files"]}:
        return {}, None
    inspection = read(packet.with_name("inspection.yaml"))
    if (not manifest.get("upstream_commit") or inspection.get("commit") != manifest["upstream_commit"]
            or inspection.get("repository","").casefold() !=
            f"{data['project_github_user']}/{data['project_github_repository']}".casefold()):
        return {}, None
    text = (folder/"README.upstream.md").read_text(encoding="utf-8",errors="replace")
    products, reason, ids = evidence(data, text, design_count(inspection))
    return (dict(project_products=products) if products else {}), dict(reason=reason,ids=ids)
