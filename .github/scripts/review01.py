from pathlib import Path
import re,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
p=root/'04-exercises-review/01-state-grid-2024/01-circuits-machines.tex'
s=p.read_text(encoding='utf-8')
if '% REVIEW01: 电路单选1—25' in s:
    raise SystemExit('本批修订已经应用，不重复执行')
a,b=s.split('\\chapter{电路解析}',1)
def once(old,new):
    global a
    assert a.count(old)==1,old
    a=a.replace(old,new,1)
once(r'\option{C}{\(\sqrt{R^{2}+(314 L-1 / 314 C)^{2}}\)}',r'\option{C}{\(\sqrt{R^2+(314L-1/(314C))^2}\)}')
once(r'\option{D}{\(\sqrt{R^{2}+(314 L+1 / 314 C)^{2}}\)}',r'\option{D}{\(\sqrt{R^2+(314L+1/(314C))^2}\)}')
once('\\question{17}{如图所示，电容器由电源\\(u\\)通过\\(R\\)充电换路后，向\\(R\\)放电，如\\(R\\)＞\\(R\\)，则（ ）。}\nS1212\\par',r'\question{17}{如图所示，电容器由电源 \(u_{\mathrm S}\) 通过 \(R_1\) 充电，换路后经 \(R_2\) 放电。若 \(R_1>R_2>0\)，则（ ）。}')
once('\\question{18}{两台\\(U\\)\\(/\\)\\(U\\)=220V/110V的单相变压器，按如图所示连接在\\(U\\)=220V的电源上，二次侧开路；若二次侧有一个变压器绕组反接，则输出电压\\(U\\)为（ ）。}\n1N2N12\\par',r'\question{18}{两台额定电压比 \(U_{1\mathrm N}/U_{2\mathrm N}=220/110\) 的单相变压器按图连接在 \(U_1=220\,\mathrm V\) 的电源上，二次侧开路。若二次侧有一个变压器绕组反接，则输出电压 \(U_2\) 为（ ）。}')
once('\\question{20}{如图所示，电压\\(U\\)\\textsubscript{C}=（ ）。}\n1\\par',r'\question{20}{如图所示，电压 \(U_{C_1}\) 为（ ）。}')
old=a.index(r'\[0.5\sqrt 2\rm A\]');end=a.index(r'\question{25}',old)
assert a[old:end].count(r'\question{24}')==1 and a[old:end].count(r'\option{')==4
a=a[:old]+r'''\question{24}{已知正弦交流电流 \(i(t)\) 的周期 \(T=1\,\mathrm{ms}\)、有效值 \(I=0.5\,\mathrm A\)，且 \(i(0)=0.5\sqrt2\,\mathrm A\)，则其时间函数为（ ）。}
\bookpic{13mm}{images/image_025.jpg}
\option{A}{\(i(t)=0.5\sqrt2\sin(1000t)\,\mathrm A\)}
\option{B}{\(i(t)=0.5\sin(2000\pi t)\,\mathrm A\)}
\option{C}{\(i(t)=0.5\sqrt2\sin(2000\pi t+90^\circ)\,\mathrm A\)}
\option{D}{\(i(t)=0.5\sqrt2\sin(1000\pi t+90^\circ)\,\mathrm A\)}
'''+a[end:]
start=b.index(r'\question{1}{\answerlabel{}C');end=b.index(r'\question{26}{\answerlabel{}C',start)
assert re.findall(r'\\question\{(\d+)\}',b[start:end])==[str(i) for i in range(1,26)]
new=r'''% REVIEW01: 电路单选1—25
\question{1}{\answerlabel{}C\analysislabel{}正弦稳态下，串联阻抗为 \(Z=R+\mathrm j(\omega L-1/(\omega C))\)。}
工频 \(f=50\,\mathrm{Hz}\)，故 \(\omega=2\pi f\approx314\,\mathrm{rad/s}\)，于是
\[|Z|=\sqrt{R^2+\left(314L-\frac{1}{314C}\right)^2}.\]
电抗应作代数差后与电阻平方求和，不能把电阻、电感、电容的数值直接相加。原解析图中的公式已转写为可编辑公式。
\question{2}{\answerlabel{}A\analysislabel{}由图，\(L_1=8\,\mathrm H\)、\(L_2=1\,\mathrm H\)、\(M=2\,\mathrm H\)，次级短路。}
取图示同名端参考方向，\(0=\mathrm j\omega(M\dot I_1+L_2\dot I_2)\)，故 \(\dot I_2=-M\dot I_1/L_2\)。代入初级方程得
\[L_{\rm eq}=L_1-M^2/L_2=4\,\mathrm H.\]
与 \(C=1\,\mathrm{\mu F}\) 并联谐振，电纳虚部为零，
\[f_0=\frac{1}{2\pi\sqrt{L_{\rm eq}C}}\approx79.58\,\mathrm{Hz}.\]
\question{3}{\answerlabel{}A\analysislabel{}在无冲激电流和冲激电压的通常换路条件下，\(u_C(0^+)=u_C(0^-)\)、\(i_L(0^+)=i_L(0^-)\)。}
若换路后的新稳态与原状态不同，储能元件须经过有限时间改变状态。仅有开关、独立源或参数变化并不足以保证出现过渡过程。
\question{4}{\answerlabel{}D\analysislabel{}工频下将线圈视为串联 \(RL\) 模型。}
\[I=\frac{220}{\sqrt{200^2+(2\pi\cdot50\cdot7.3)^2}}\,\mathrm A\approx0.0956\,\mathrm A.\]
最接近选项 D 的 \(0.1\,\mathrm A\)。这里电源电压及电流均为有效值。
\question{5}{\answerlabel{}A\analysislabel{}同一组三相负载阻抗 \(Z=R+\mathrm jX\) 不变，线电压 \(U_L\) 不变。}
星形时相电压为 \(U_L/\sqrt3\)，三角形时为 \(U_L\)。若 \(R>0\)，则
\[P_Y=\frac{U_L^2R}{|Z|^2},\qquad P_\Delta=\frac{3U_L^2R}{|Z|^2}=3P_Y.\]
因此有功功率增大为三倍；纯无功负载的有功功率始终为零，原题隐含普通耗能负载条件。
\question{6}{\answerlabel{}C\analysislabel{}图中 \(L=50\,\mathrm{mH}\)，串联电阻 \(R=5+20=25\,\Omega\)。}
时间常数 \(\tau=L/R=2\,\mathrm{ms}\)。经过 \(3\tau\) 至 \(5\tau\)，暂态幅值分别剩余约 5.0\% 和 0.67\%，工程上可认为过渡结束，即约 6 至 10 ms，并非严格降为零。
\question{7}{\answerlabel{}C\analysislabel{}因为 \(X_L=X_C=R\)，并联电感、电容电流相量互相抵消，电源电流等于电阻支路电流。}
取 \(\dot U=3R\angle0^\circ\,\mathrm V\)，则 \(\dot I_R=3\angle0^\circ\,\mathrm A\)、\(\dot I_C=3\angle90^\circ\,\mathrm A\)。所以 A3 读数为 3 A，A2 读数为 \(|3+3\mathrm j|=3\sqrt2\approx4.24\,\mathrm A\)。
\question{8}{\answerlabel{}B\analysislabel{}受控源的输出由控制电压或电流决定。等效变换必须保留控制关系，若变换后控制量不再直接可见，须用等效变量明确表示它，不能简单消去。}
\question{9}{\answerlabel{}B\analysislabel{}取正相序，\(\dot U_A=U_\phi\angle0^\circ\)、\(\dot I_A=3\angle(-\varphi)\,\mathrm A\)，图示电压线圈测量 \(\dot U_{BC}=380\angle(-90^\circ)\,\mathrm V\)。}
\[W=\Re(\dot U_{BC}\dot I_A^*)=380\cdot3\sin\varphi=684\,\mathrm W.\]
故 \(\sin\varphi=0.6\)，在普通耗能负载的约定下 \(\cos\varphi=0.8\)。注意此接法读数不是三相总有功功率。
\question{10}{\answerlabel{}D\analysislabel{}稳定一阶电路零输入响应为 \(x(t)=x(0^+)\mathrm e^{-t/\tau}\)，其中 \(\tau>0\)，稳态分量为零。}
\[\frac{x(\tau)}{x(0^+)}=\mathrm e^{-1}\approx0.368\qquad(x(0^+)\ne0).\]
因此非零暂态经一个时间常数衰减至初值的约 36.8\%，可使用三要素法。
\question{11}{\answerlabel{}B\analysislabel{}串联 \(RLC\) 自由响应的特征方程为 \(s^2+(R/L)s+1/(LC)=0\)。}
欠阻尼要求 \(R^2<4L/C\)，临界电阻
\[R_{\rm c}=2\sqrt{L/C}=2\sqrt{1/10^{-6}}\,\Omega=2000\,\Omega.\]
在 \(0<R<R_{\rm c}\) 时为衰减振荡，等于临界值时为临界阻尼，大于时为过阻尼。\(R=0\) 为无阻尼。另有串联谐振角频率 \(\omega_0=1/\sqrt{LC}\)，品质因数 \(Q=\sqrt{L/C}/R\)（\(R>0\)）。
\question{12}{\answerlabel{}A\analysislabel{}按直角坐标与极坐标互换，\(F_2=5(\cos143^\circ+\mathrm j\sin143^\circ)\approx-3.993+3.009\mathrm j\)。}
故 \(F_1+F_2\approx-8.993-1.991\mathrm j\approx-9-2\mathrm j\)。又 \(F_1=5\sqrt2\angle(-135^\circ)\)，所以 \(F_1/F_2=\sqrt2\angle(-278^\circ)=\sqrt2\angle82^\circ\)。
\question{13}{\answerlabel{}B\analysislabel{}原图按汇合三条及以上支路的本质节点计数：上方三个汇合点和下方公共导线共四个。}
若把只连接两个元件的接点也作为普通节点，则另有两个，合计六个；原题未明示计数约定，按教材的本质节点口径选 B。
\question{14}{\answerlabel{}B\analysislabel{}对正内阻 \(R_0=50\,\Omega\) 的戴维南电源，负载功率为}
\[P_R=\frac{220^2 R}{(50+R)^2},\qquad R\ge0.\]
由 \((R+50)^2\ge4\cdot50R\)，等号仅在 \(R=50\,\Omega\) 时成立，最大功率为 \(242\,\mathrm W\)。
\question{15}{\answerlabel{}C\analysislabel{}列网孔方程时，受控源先按其电源形式列式，再将控制量用网孔电流表示并联立。}
有伴电压源可直接列 KVL；单一网孔的理想电流源可直接确定该网孔电流，共有电流源通常采用超网孔和约束式。不能不加条件地删除电流源串联元件：若只求该二端支路的外部特性且无控制量关联，可以等效省略；内部电压、功率及控制关系仍须保留。原题 D 表述过于绝对。
\question{16}{\answerlabel{}B\analysislabel{}常规电阻电路网孔电流法用 KVL，将电阻压降写为电阻与相应支路电流之积，电压源直接入式。遇理想电流源用超网孔或电流约束，并非所有电流源都能转换成电压源。}
\question{17}{\answerlabel{}B\analysislabel{}由图，位置 1 充电时 \(\tau_{\rm ch}=R_1C\)，位置 2 放电时 \(\tau_{\rm dis}=R_2C\)。}
因 \(R_1>R_2>0\)、\(C>0\)，故 \(\tau_{\rm ch}>\tau_{\rm dis}\)。按达到同一相对误差所需时间衡量，放电更快。
\question{18}{\answerlabel{}D\analysislabel{}由图，两台相同变压器一次侧串联，二次侧串联开路。在理想对称分压模型下，每台一次侧电压为 110 V，每台二次侧为 55 V。}
其中一个二次绕组反接后，输出电压为 \(U_2=55-55=0\,\mathrm V\)。实际器件存在参数差异时抵消未必严格为零。
\question{19}{\answerlabel{}C\analysislabel{}以底部公共节点为参考，10 欧姆电阻两端节点电位分别为 2 V 和 4 V。按图示向右的参考方向，}
\[I'=\frac{2-4}{10}\,\mathrm A=-0.2\,\mathrm A.\]
由节点电流定律 \(I=I'+0.1=-0.1\,\mathrm A\)，负号说明实际方向与图示方向相反。
\question{20}{\answerlabel{}B\analysislabel{}图中电容 \(C_1=2\,\mathrm F\)、\(C_2=4\,\mathrm F\) 串联于 6 V 电源。在无初始净电荷的串联分压条件下，两电容电荷量大小相等。}
\[U_{C_1}=\frac{C_2}{C_1+C_2}U=\frac{4}{2+4}\cdot6\,\mathrm V=4\,\mathrm V.\]
\question{21}{\answerlabel{}A\analysislabel{}设 \(\omega=2\pi\cdot50\,\mathrm{rad/s}\)。根据两次测得的有效值，}
\[R^2+\omega^2L^2=(220/4.4)^2,\quad R^2+4\omega^2L^2=(220/2.3)^2.\]
两式相减，\(L=\sqrt{[(220/2.3)^2-50^2]/3}/\omega\approx0.1499\,\mathrm H\)，再求 \(R=\sqrt{50^2-\omega^2L^2}\approx16.8\,\Omega\)。考虑题面电流的舍入，选项 A 最接近。
\question{22}{\answerlabel{}C\analysislabel{}常规节点电压法依据 KCL，用电导乘以节点电压差表示电阻支路电流，独立电流源作为已知注入量。理想电压源可用超节点或附加约束处理，无须强行等效。}
\question{23}{\answerlabel{}D\analysislabel{}在开路电压、短路电流采用一致的参考方向，且戴维南等效电阻为有限值时，\(U_{\rm oc}=R_{\rm eq}I_{\rm sc}\)。}
代入 \(U_{\rm oc}=8\cdot16\,\mathrm V=128\,\mathrm V\)。
\question{24}{\answerlabel{}C\analysislabel{}由 \(T=10^{-3}\,\mathrm s\)，角频率 \(\omega=2\pi/T=2000\pi\,\mathrm{rad/s}\)，峰值 \(I_m=\sqrt2 I=0.5\sqrt2\,\mathrm A\)。}
设 \(i(t)=I_m\sin(\omega t+\varphi)\)，由 \(i(0)=I_m\) 得 \(\sin\varphi=1\)，即 \(\varphi=90^\circ\pmod{360^\circ}\)，所以
\[i(t)=0.5\sqrt2\sin(2000\pi t+90^\circ)\,\mathrm A.\]
\question{25}{\answerlabel{}D\analysislabel{}电路等效要求外部端口的电压电流关系相同，并不要求内部元件、支路电流或内部功率分配相同。}
KCL、KVL 的代数符号取决于参考方向；非零计算结果为负表示实际方向与参考方向相反。理想电压源和理想电流源不能作为有限内阻源直接互换。
'''
s2=a+'\\chapter{电路解析}'+b[:start]+new+b[end:]
assert len(re.findall(r'\\question\{',s2))==len(re.findall(r'\\question\{',s))
p.write_text(s2,encoding='utf-8')
print('review 01 applied')
