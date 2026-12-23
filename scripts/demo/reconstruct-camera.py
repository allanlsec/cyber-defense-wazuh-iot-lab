#!/usr/bin/env python3
"""Offline synthetic IoT panel reconstruction. Creates only its own new files.
No network, camera, authentic credentials, exploitation, or private recordings."""
import argparse
import hashlib
import html
import json
import shutil
from pathlib import Path

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

STYLE = """
*{box-sizing:border-box}body{margin:0;background:#0a1322;color:#e0edfa;font-family:Arial,sans-serif}
.page{padding:34px;max-width:1440px;margin:auto}.eyebrow{font-size:14px;letter-spacing:1.8px;color:#7cb2d9;font-weight:bold}
h1{font-size:30px;margin:9px 0 7px}p{line-height:1.5;color:#a7bdd1}.callout{color:#d9eaf7;background:#1c3247;border:1px solid #395973;padding:12px 16px;border-radius:8px}
.columns{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:22px}.single{margin-top:22px}
.panel{background:#132336;border:1px solid #36516a;border-radius:12px;overflow:hidden}.bar{display:flex;justify-content:space-between;align-items:center;padding:16px 19px;background:#1a3047;border-bottom:1px solid #36516a}
.status{font-size:12px;color:#7ce8bf;font-weight:bold}.bad .status{color:#ffac9e}.content{padding:18px}.video{height:155px;background:#0c1827;border:1px solid #3b566a;border-radius:8px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;font-weight:bold;letter-spacing:.5px;color:#9fb7c7}
.bad .video{border-color:#f08b7c;background:#442629;color:#ffd0c4;font-size:18px}.hint{font-weight:normal;font-size:12px;color:#a7bdd1;margin-top:12px}.bad .hint{color:#ffd0c4}
table{border-collapse:collapse;width:100%;margin-top:14px}td{padding:10px 5px;border-bottom:1px solid #304659;font-size:13px}td:last-child{text-align:right;color:#d4ebfa}.foot{font-size:12px;opacity:.9;margin:14px 0 0}
@media(max-width:800px){.columns{grid-template-columns:1fr}.page{padding:16px}}
"""

def card(defaced=False):
    status = "INTEGRIDADE ALTERADA" if defaced else "ESTADO BASELINE"
    msg = "DEFACE SIMULADO" if defaced else "PAINEL ADMINISTRATIVO FICTÍCIO"
    sub = "Conteúdo visual alterado pelo próprio demo local" if defaced else "Sem vídeo real · dispositivo fictício"
    content_state = "Alterado" if defaced else "Original"
    return f'<section class="panel {"bad" if defaced else ""}"><div class="bar"><strong>IoT Camera · LAB</strong><span class="status">{status}</span></div><div class="content"><div class="video">{msg}<span class="hint">{sub}</span></div><table><tr><td>Dispositivo</td><td>CAM-FICTICIA-01</td></tr><tr><td>Dados de configuração</td><td>Sintéticos</td></tr><tr><td>Integridade HTML</td><td>{content_state}</td></tr><tr><td>Conexão externa</td><td>Nenhuma</td></tr></table></div></section>'

def page(title, body):
    return f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)}</title><style>{STYLE}</style><main class="page"><div class="eyebrow">CYBER DEFENSE · DEMONSTRAÇÃO CONTROLADA</div><h1>{html.escape(title)}</h1><div class="callout">RECONSTRUÇÃO ILUSTRATIVA — não é captura do dispositivo real nem evidência histórica.</div>{body}<p class="foot">Réplica local sem rede, sem marca de fabricante e sem credenciais. Arquivos e dados fictícios gerados pelo exercício.</p></main></html>'

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", default="local-demo", type=Path)
    args=ap.parse_args()
    out=args.output
    if out.exists() or out.is_symlink():
        ap.error("Output must not exist; refusing to overwrite.")
    out.mkdir(parents=True, exist_ok=False)
    fixture={"provenance":"synthetic_offline_fixture_not_a_shodan_result","ip":"192.0.2.20","service":"example-admin-panel","exposed_hypothetically":True,"default_credentials_risk":"hypothetical","firmware_status":"not_verified","network_access_performed":False}
    write_json(out/"exposure-fixture.json",fixture)
    data={"provenance":"invented demonstration data; no real camera","device":"CAM-FICTICIA-01","records":[{"record_id":f"DUMMY-{i:02d}","event":"test-motion","value":"synthetic"} for i in range(1,4)]}
    write_json(out/"synthetic-data.json",data)
    baseline=out/"baseline.html"
    baseline.write_text(page("Estado anterior à alteração",'<div class="single">'+card()+'</div>'),encoding="utf-8")
    active=out/"active-panel.html"
    shutil.copyfile(baseline,active)
    before=sha(active)
    # Copy only the file created by this demo; no data collection or transmission.
    shutil.copyfile(out/"synthetic-data.json",out/"exported-data.json")
    # Model integrity loss by changing the disposable UI locally.
    active.write_text(page("Alteração visual simulada",'<div class="single">'+card(True)+'</div>'),encoding="utf-8")
    after=sha(active)
    shutil.copyfile(active,out/"defaced.html")
    shutil.copyfile(baseline,active)
    restored=sha(active)
    (out/"comparison.html").write_text(page("Dois estados do painel de câmera",'<p>Confidencialidade: cópia de três registros de teste. Integridade: alteração visual e restauração local.</p><div class="columns">'+card()+card(True)+'</div>'),encoding="utf-8")
    original_data_hash=sha(out/"synthetic-data.json")
    copied_data_hash=sha(out/"exported-data.json")
    metrics={"provenance":"actual local computation using synthetic demonstration data, not historical TCC","records_copied":len(data["records"]),"bytes_copied":(out/"exported-data.json").stat().st_size,"synthetic_original_sha256":original_data_hash,"synthetic_copy_sha256":copied_data_hash,"export_integrity_equal":original_data_hash==copied_data_hash,"baseline_sha256":before,"defaced_sha256":after,"restored_sha256":restored,"deface_changed_integrity":before!=after,"restoration_equal":before==restored,"external_network_used":False}
    write_json(out/"metrics.json",metrics)
    # Optional detection-engineering fixture, not an actual SIEM alert.
    events=[
        {"lab_event":"exposure_context","state":"synthetic"},
        {"lab_event":"synthetic_export","records":metrics["records_copied"],"bytes":metrics["bytes_copied"]},
        {"lab_event":"deface_simulated","changed":metrics["deface_changed_integrity"]},
        {"lab_event":"restore_verified","restored":metrics["restoration_equal"]}
    ]
    with (out/"iot-demo-events.jsonl").open("w",encoding="utf-8") as f:
        for evt in events:
            f.write(json.dumps({"lab_provenance":"synthetic_iot_demo",**evt})+"\n")
    assert metrics["export_integrity_equal"] and metrics["deface_changed_integrity"] and metrics["restoration_equal"]
    print("Offline demo completed; 3 synthetic records copied; integrity change and restoration verified.")

if __name__=="__main__":
    main()
