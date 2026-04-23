from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

def _handle_ConnectionUp(event):
    log.info("Switch connected")

def _handle_PacketIn(event):
    packet = event.parsed
    in_port = event.port

    msg = of.ofp_flow_mod()

    # ✅ IMPORTANT: match ONLY on in_port
    msg.match = of.ofp_match(in_port=in_port)

    # ✅ VERY IMPORTANT: keep flows alive
    msg.idle_timeout = 30
    msg.hard_timeout = 60
    msg.priority = 100

    # 🔴 DROP h1
    if in_port == 1:
        log.info("Installing DROP rule for h1")
        # no actions = drop

    else:
        log.info("Installing FORWARD rule")
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))

    event.connection.send(msg)

def launch():
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)

