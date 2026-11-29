"""Optional interoperability check using an existing CyMCPHub binary; no Hub build."""
import json,os,socket,subprocess,tempfile,time,unittest,urllib.error
from pathlib import Path
from test_interface import prepare,stop_owned
from test_access_profiles import ROOT,REPORTS,EDITOR,CLI,endpoint_call,check_discovery

@unittest.skipUnless(os.environ.get("CYGAME_MCP_HUB_EXE"),"Set CYGAME_MCP_HUB_EXE to an existing Hub companion")
class HubDiscovery(unittest.TestCase):
 def test_anonymous_port_inventory_free_and_protected(self):
  with tempfile.TemporaryDirectory(prefix="cymcp-hub-discovery-",dir=REPORTS) as td:
   root=Path(td);prepare(root)
   editor=subprocess.Popen([str(EDITOR),"--root",str(root),"--panel","assistant","--exit-after","60"])
   server=None
   try:
    until=time.monotonic()+12
    while True:
     self.assertIsNone(editor.poll());self.assertLess(time.monotonic(),until)
     try:endpoint=json.loads((root/"data/ipc/automation.json").read_text(encoding="utf8"));break
     except (FileNotFoundError,PermissionError):time.sleep(.03)
    check_discovery(self,endpoint["url"],False)
    sock=socket.socket();sock.bind(("127.0.0.1",0));port=sock.getsockname()[1];sock.close()
    protected=f"http://127.0.0.1:{port}"
    env=dict(os.environ);token="isolated-hub-test-token-32-characters-minimum";env["CYGAME_MCP_TOKEN"]=token
    server=subprocess.Popen([str(CLI),"--root",str(root),"--access-profile","protected","serve","--port",str(port)],env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    until=time.monotonic()+8
    while True:
     self.assertIsNone(server.poll());self.assertLess(time.monotonic(),until)
     try:status,_=endpoint_call(protected+"/v1","scene_list");break
     except (urllib.error.URLError,TimeoutError):time.sleep(.03)
    self.assertEqual(status,401);check_discovery(self,protected,True)
    self.assertEqual(endpoint_call(protected+"/v1","scene_list",token=token)[0],200)
    self.assertEqual(endpoint_call(protected+"/v1","property_set",{"entityId":"hero","propertyId":"name","value":"must be refused"},token)[0],403)
    # Keep Hub configuration and state isolated. The Hub, not the app, scans ports.
    env=dict(os.environ);env.pop("CODEX_HOME",None);env.pop("CYMCP_HUB_CONFIG",None)
    for key,folder in (("USERPROFILE","home"),("APPDATA","roaming"),("LOCALAPPDATA","local"),("CYMCP_HUB_DATA","hub-data")):
     path=root/folder;path.mkdir();env[key]=str(path)
    completed=subprocess.run([env["CYGAME_MCP_HUB_EXE"],"--workspace",str(root),"--list"],env=env,capture_output=True,timeout=35)
    self.assertEqual(completed.returncode,0,completed.stderr);inventory=json.loads(completed.stdout)
    self.assertTrue(inventory["inventory"]["portScanEnabled"])
    evidence=[]
    for base,expected in ((endpoint["url"],"verified"),(protected,"authentication_required")):
     found=[item for item in inventory["servers"] if item.get("connection",{}).get("url","").rstrip("/")==base+"/mcp"]
     self.assertEqual(len(found),1,{"expectedUrl":base+"/mcp","matchingAppEntries":[item for item in inventory["servers"] if item.get("serverName")=="CyGameSDK"]})
     item=found[0];self.assertEqual(item["status"],expected);self.assertEqual(item["serverName"],"CyGameSDK");self.assertEqual(item["serverVersion"],"0.7.5");self.assertEqual(item["source"],"Local TCP")
     evidence.append({"profile":"free" if expected=="verified" else "protected","status":expected,"serverName":item["serverName"],"serverVersion":item["serverVersion"],"source":item["source"]})
    (REPORTS/"cymcp-hub-discovery.json").write_text(json.dumps({"passed":True,"anonymousPortInventory":True,"servers":evidence},indent=2),encoding="utf8")
   finally:
    if server is not None:server.terminate();server.communicate(timeout=8)
    stop_owned(editor)

if __name__=="__main__":unittest.main(verbosity=2)
