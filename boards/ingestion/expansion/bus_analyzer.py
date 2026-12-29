"""Build reviewed Bus Pirate sheet groups, binding all listed ports to measured nets."""
from collections import defaultdict
import re

def profile(v,doc):
    parts=doc['components']
    refs=set(parts)
    nodes=[]
    children={}
    used=set()
    sheets=defaultdict(set)
    for r,c in parts.items():
        sheets[c['sheet']].add(r)
    def add(path,label,primary,group,note,nested=()):
        group=set(group)
        if primary not in group or used & group or group-refs:raise ValueError((primary,used&group,group-refs))
        nodes.append([path,label,[primary,*sorted(group-{primary})],note])
        used.update(group)
        subs=[]
        for key,name,pattern in nested:
            selected=sorted(r for r in group if re.fullmatch(pattern,r))
            if not selected:raise ValueError('Empty nested module '+key)
            subs.append(dict(module=key,label=name,refs=selected,note='See '+name.lower()+' in the source sheet.'))
        if subs:children['B'+str(len(nodes))]=subs
    micro=sheets['/micro-rp2040/']
    rev6='U1' in parts and parts['U1']['value']=='RP2350B'
    mcu='U1' if rev6 else 'U103'
    rail='U3 C10 C11' if rev6 else 'U1 C2 C3 C4'
    add('controller/microcontroller','RP2350B' if rev6 else 'Main controller',mcu,micro-set(('J201 J202 C201 C202 L201 R201 R202 R203 R204 U401 C401 C402 U102 C121 U105 SW101 SW102 R101 R102 '+rail).split()),
        'RP2350B routes SPI, QSPI, the logic analyzer bus and analog channel selection.' if rev6 else 'U103 routes eight data lines, eight direction lines, SWD, USB, SPI and QSPI. The sheet and symbol disagree about its family.',
        [('crystal','Oscillator network','Y101|R2|C10[56]'),('analog_supply','Analog supply filters','R1|R103|C109|C4' if rev6 else 'R1|R103|C109|C5')])
    add('programming/swd','SWD','J201',['J201'],'SWDIO and SWCLK with a common ground.')
    add('connector/usb/type_c','USB-C','J202','J202 C201 C202 L201 R201 R202 R203 R204'.split(),
        'USB power entry with filtered VBUS and two series data resistors.',
        [('usb_type_c_sink','CC returns','R201|R204'),('series','Data resistors','R202|R203'),('input_filter','VBUS filtering','C20[12]|L201')])
    add('power_supply/linear_regulator','1.1 V supply',rail.split()[0],rail.split(),rail.split()[0]+' connects +VUSB to +1V1.')
    add('power_supply/linear_regulator','3.3 V supply','U401','U401 C401 C402'.split(),'U401 supplies +3V3 from +VUSB.')
    add('memory/flash','QSPI flash','U102','U102 SW101 R101 R102'.split(),'W25Q128 with an optional bias and SW101 on QSPI_SS.',
        [('boot_select','Boot selection','SW101|R10[12]')])
    add('memory/flash','SPI flash','U105',['U105','C121'],'MT29F1G01 on SPI_CLK, SPI_CDI and SPI_CDO with independent FLASH_CS.')
    add('input/switch','User button','SW102',['SW102'],'SW102 connects BUTTONS to ground.')
    io=sheets['/bpu-iobufffer/']
    add('connector/header/gpio','Probe headers','J301',['J301','J302'],'J301 includes VREF_VOUT. Both headers carry BPIO0 through BPIO7 and ground.')
    add('level_translation/integrated','Bidirectional GPIO','U301',io-{'J301','J302'},
        'Eight individually directed channels between the controller and external I/O.',
        [('translator','Channel '+str(i-1),'U30'+str(i)) for i in range(1,9)]+[('bypass','Local bypass','C3.*'),('resistor_network','Resistor networks','RN3.*')])
    add('power_supply/current_limit','Adjustable probe supply','U403',sheets['/bpu-current_limiter/'],
        'AP2127 adjustment, current measurement and cutoff control share this sheet.',
        [('current_sense','Current sensing','U601'),('limit_detection','Limit detection','U602'),('regulator_control','Adjustment amplifier','U603')])
    add('lighting/addressable_led','Addressable LEDs','LED701',sheets['/leds/'],
        'SK6812 devices on the LED data chain.',[('bypass','LED bypass','C7.*')])
    expansion=sheets['/IO-expand-595-mux/']
    add('display/panel','TFT display','LCD201','LCD201 Q202 R208 R209'.split(),'SPI display with a switched backlight.',
        [('backlight','Backlight control','Q202|R20[89]')])
    if rev6:
        add('level_translation/integrated','Control bus','U503','U503 RN315 RN1 R3 R4'.split(),
            'U503 translates multiplexer selection, LED data and pull-up control.')
        add('level_translation/integrated','Logic analyzer inputs','U2','U2 C3 C9'.split(),
            'U2 maps BPIO0 through BPIO7 to LA_BPIO0 through LA_BPIO7.')
    else:
        add('communication/io_expander','Output registers','U501','U501 U502 U503 R501 RN315 R316 R313'.split(),
        'Two shift registers and an octal buffer control selection, pull-ups and display control signals.',
        [('shift_register','Serial registers','U50[12]'),('buffer','Output buffer','U503')])
    add('configuration/pullup','Selectable pull-ups','Q300',[r for r in expansion if re.fullmatch('Q30[0-7]|RN31[12]',r)],
        'PULLUP_EN switches the BPIO pull-up networks.')
    add('analog/multiplexer','Analog monitoring','U402',expansion-used,
        'CD4067 selection and amplifiers feed the monitored signal back to AMUX_OUT.',
        [('signal_buffer','Channel amplifiers','U50[45]'),('reference','Reference amplifier','U506'),('output','Output amplifier','U404')])
    if refs!=used:raise ValueError('Check sheet differences '+str(refs-used))
    nets=[{p['net'] for r in node[2] for p in parts[r]['pins'] if p.get('net')} for node in nodes]
    edges=[]
    for i,ns in enumerate(nets):
        for j,vs in enumerate(nets[:i]):
            shared=sorted(n for n in ns&vs if not n.startswith(('Net-','unconnected','GND','+')))
            if shared:edges.append([j,i,shared[0] if len(shared)==1 else 'Signals',*shared])
    for i,j,n in [(2,3,'+VUSB'),(2,4,'+VUSB'),(3,0,'+1V1'),(4,0,'+3V3')]:
        edges.append([i,j,n,n])
    return dict(title=v['project'],pattern=['board_pattern','interface','bus_analyzer'],family='bus_analyzer',
        note='Probe signals cross eight level translators. The schematic separates analog monitoring, current limiting, addressable LEDs and processor functions.',
        check='Confirm the population and voltage domains before reusing this circuit. U2 connects the probe lines to dedicated analyzer inputs.' if rev6 else 'Confirm U103 against the fitted board. The processor sheet name refers to RP2040 but the ESPx symbol and QFN60 package do not identify a verified orderable part.',
        nodes=nodes,edges=edges,nested=children)
