import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.set_page_config(page_title="检验科外来人员登记", page_icon="🏥")

if 'stage' not in st.session_state:
    st.session_state.stage = 'disclaimer'
             
def show_disclaimer():
    st.title("⚠️ 检验科外来人员生物安全风险告知书")
    st.write("您好！欢迎您来到上饶市立医院检验科。为确保您的人身安全，防止实验室相关感染的发生，依据《病原微生物实验室生物安全管理条例》《实验室生物安全通用要求》等相关法律法规，特向您告知以下生物安全风险和注意事项，请您认真阅读并严格遵守。")
    
    # 合并为一个大的展开区域
    with st.expander("点击此处阅读完整风险告知与防护要求 (必读)", expanded=True):
        st.markdown("### 一、告知目的")
        st.write("本告知书旨在向进入检验科区域的外来人员说明可能接触到的生物安全危害因素、准入条件及防护要求，确保您在知情的情况下进入检验科。")
        
        st.markdown("---") # 分割线
        
        st.markdown("### 二、生物安全风险告知")
        st.write("- **生物危害风险**：标本可能携带乙型肝炎病毒、丙型肝炎病毒、HIV、结核分枝杆菌及其他病原微生物，通过呼吸道吸入、皮肤黏膜接触、针刺伤等途径可能导致感染。")
        st.write("- **化学危害风险**：实验区域可能接触腐蚀性、刺激性化学试剂。")
        st.write("- **物理危害风险**：存在机械伤害（离心机等）及高温烫伤风险。")
        st.write("- **气溶胶暴露风险**：标本离心、开盖、振荡等操作可能产生含病原体的气溶胶。")     
 
        st.markdown("### 三、进入条件与准入要求")
        st.write("- **审批制度**：外来人员进入检验科，必须事先取得科室负责人批准，并登记来访事由及时间。")
        st.write("- **陪同制度**：外来人员进入实验室区域，须由科室指定专人全程陪同，不得独自在实验区域内活动。")
        
        st.markdown("### 四、外来人员防护要求")
        st.write("- **进入前准备**：穿戴实验室工作服（或隔离衣）、一次性医用帽、外科口罩、手套、必要时佩戴护目镜。")
        st.error("【禁止行为】：严禁触摸、操作未经许可的仪器设备和标本；严禁在实验区域内饮食、饮水、吸烟、化妆等；严禁随意丢弃个人物品；严禁擅自操作实验室设备；严禁将实验区域的任何物品带出实验室。")
        st.write("- **离开要求**：在指定区域按顺序脱卸防护用品，投入黄色医疗废物袋，并进行手部卫生。")

    if st.button("本人已认真阅读并充分理解上述告知书内容，愿意严格遵守相关规定，继续登记"):
        st.session_state.stage = 'form'
        st.rerun()

def show_form():
    st.title("📝 实验室访问登记表")
    with st.form("visitor_form"):
        name = st.text_input("访问人姓名")
        phone = st.text_input("联系电话")
        purpose_option = st.selectbox("访问目的", ["学术交流", "设备维修", "参观访问", "其他"])
        
        custom_purpose = st.text_input("请输入具体的访问目的") if purpose_option == "其他" else None
        
        submit = st.form_submit_button("提交登记")
        
        if submit:
            purpose = custom_purpose if purpose_option == "其他" else purpose_option
            
            if not name or not phone or (purpose_option == "其他" and not custom_purpose):
                st.error("请填写完整信息！")
            else:
                record = pd.DataFrame([{
                    "时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "姓名": name,
                    "目的": purpose,
                    "电话": phone
                }])
                
                if not os.path.isfile('visitor_log.csv'):
                    record.to_csv('visitor_log.csv', index=False, encoding='utf-8-sig')
                else:
                    record.to_csv('visitor_log.csv', mode='a', header=False, index=False, encoding='utf-8-sig')
                
                st.session_state.stage = 'success'
                st.rerun()

def show_success():
    st.success("登记信息已提交，祝您访问顺利！")
    if st.button("重新登记"):
        st.session_state.stage = 'disclaimer'
        st.rerun()

if st.session_state.stage == 'disclaimer':
    show_disclaimer()
elif st.session_state.stage == 'form':
    show_form()
elif st.session_state.stage == 'success':
    show_success()

# 在您的代码中添加这个函数
def download_data():
    if os.path.exists('visitor_log.csv'):
        with open('visitor_log.csv', 'rb') as f:
            st.download_button(
                label="📥 点击下载所有登记数据 (CSV)",
                data=f,
                file_name="visitor_log.csv",
                mime="text/csv"
            )
    else:
        st.warning("暂无数据可下载。")

if st.sidebar.checkbox("管理员登录"):
    password = st.sidebar.text_input("请输入管理密码", type="password")
    if password == "您的密码":
        show_admin_dashboard()