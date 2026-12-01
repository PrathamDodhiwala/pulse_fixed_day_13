import re
import html
from collections import Counter
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='PULSE | Feedback Intelligence', page_icon='💬', layout='wide')
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');
:root{--ink:#29233e;--muted:#7c748a;--purple:#7955b0;--coral:#f08079;--cream:#fbf8f4;--line:#e9e1e7}
.stApp{background:var(--cream);color:var(--ink);font-family:'DM Sans',sans-serif}
[data-testid="stSidebar"]{background:#fffaf7;border-right:1px solid var(--line)}
[data-testid="stSidebar"] .stRadio label{font-weight:650}
.block-container{max-width:1480px;padding-top:1.5rem;padding-bottom:3rem}
h1,h2,h3{font-family:'Manrope',sans-serif;color:var(--ink)}
[data-testid="stHeader"]{background:transparent}
.topbar{display:flex;align-items:center;justify-content:space-between;padding:12px 2px 25px;border-bottom:1px solid #e8e0e5;margin-bottom:25px}
.brand{font-size:24px;font-weight:800;letter-spacing:-1.3px;color:#2b2541}.brand b{color:#ed817b}
.top-tag{border:1px solid #e9dfe8;background:white;padding:9px 15px;border-radius:30px;color:#766d81;font-size:11px;font-weight:750;letter-spacing:1px}
.hero{position:relative;overflow:hidden;background:linear-gradient(115deg,#fff,#f7edff 70%,#ffe7e1);border:1px solid #eee1eb;border-radius:27px;padding:36px 40px;margin-bottom:24px;min-height:206px}
.hero:after{content:'✳';position:absolute;right:55px;top:-40px;font-size:225px;line-height:1;color:#cdb6ed;opacity:.33;transform:rotate(-17deg);pointer-events:none}
.hero h1{font-family:'Manrope',sans-serif;font-size:clamp(31px,4vw,53px);line-height:1.13;letter-spacing:-2px;margin:12px 0;color:#2b2440;max-width:700px;font-weight:800}
.hero p{font-size:14px;color:#766d81;max-width:630px;line-height:1.7;margin:0}
.kicker{font-size:11px;font-weight:800;color:#b05e91;letter-spacing:2.2px;text-transform:uppercase}
.section{font-size:21px;font-weight:800;color:#2b2541;letter-spacing:-.6px;margin:13px 0 14px}
.card{background:white;border:1px solid #eee5eb;border-radius:20px;padding:23px;box-shadow:0 7px 30px rgba(63,38,76,.035)}
.kpi{background:#fff;border:1px solid #eee5eb;border-radius:18px;padding:20px 22px;min-height:115px;box-shadow:0 5px 25px rgba(60,35,80,.035)}
.kpi .num{font-family:'Manrope',sans-serif;font-size:29px;font-weight:800;color:#563b80;margin-top:9px;letter-spacing:-1px}
.kpi .lab{font-size:10px;color:#8b8092;letter-spacing:1.4px;font-weight:800;text-transform:uppercase}
.sentiment{border-radius:18px;padding:25px;background:linear-gradient(130deg,#f5ecff,#fff8fb);border:1px solid #e9d8f5;min-height:155px}
.sentiment .small{font-size:11px;letter-spacing:1.5px;color:#8e79a2;font-weight:800}
.sentiment .big{font-family:'Manrope',sans-serif;font-size:39px;letter-spacing:-1.5px;font-weight:800;color:#654397;margin:7px 0}
.sentiment .desc{font-size:12px;color:#82738d}
.note{background:#fff0eb;border:1px solid #f5d8d0;border-radius:13px;padding:15px 18px;color:#7d5960;font-size:12px}
.stButton>button[kind="primary"],.stDownloadButton>button{background:#7651ac;color:white;border-radius:11px;border:0;font-weight:750;min-height:45px}
.stButton>button:hover,.stDownloadButton>button:hover{background:#604093;color:white;border:0}
[data-testid="stDataFrame"]{border:1px solid #e9dfe6;border-radius:13px;overflow:hidden}
[data-testid="stFileUploader"]{background:#fff;border:1px dashed #d9c6df;border-radius:15px;padding:10px}
div[data-baseweb="select"]>div,div[data-baseweb="input"]>div,textarea{background:#fff!important;border-radius:11px!important;border-color:#e8dfe7!important}
[data-testid="stSidebar"] div[data-baseweb="select"]>div{background:#fff!important}
[data-testid="stPlotlyChart"]{background:white;border:1px solid #eee5eb;border-radius:18px;padding:9px}

/* ACCESSIBILITY FIX — LIGHT THEME / NATIVE STREAMLIT WIDGETS */
html, body, .stApp, [data-testid="stAppViewContainer"] { color:#29233e !important; }
[data-testid="stSidebar"] { color:#29233e !important; }
[data-testid="stSidebar"] [data-testid="stWidgetLabel"],
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] *,
[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] .stCaptionContainer,
[data-testid="stSidebar"] .stCaptionContainer p { color:#453955 !important; }
/* Streamlit radio labels and navigation titles */
[data-testid="stSidebar"] [role="radiogroup"] label,
[data-testid="stSidebar"] [role="radiogroup"] label *,
[data-testid="stSidebar"] [data-baseweb="radio"] label,
[data-testid="stSidebar"] [data-baseweb="radio"] label *,
[data-testid="stSidebar"] [data-baseweb="radio"] p { color:#29233e !important; opacity:1 !important; visibility:visible !important; }
[data-testid="stSidebar"] [role="radiogroup"] label { padding:8px 4px !important; }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) { background:#f3eaff !important; border-radius:9px; }
/* Labels for inputs, select boxes, text areas and sliders */
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] *,
.stSelectbox label, .stTextArea label, .stTextInput label,
.stMultiSelect label, .stFileUploader label,
[data-testid="stTextArea"] label *,
[data-testid="stSelectbox"] label * { color:#352a46 !important; opacity:1 !important; }
/* Actual input text, selected values, and placeholders */
.stApp input, .stApp textarea,
.stApp input::placeholder, .stApp textarea::placeholder,
.stApp [data-baseweb="select"] input,
.stApp [data-baseweb="select"] [role="combobox"],
.stApp [data-baseweb="select"] [role="combobox"] *,
.stApp [data-baseweb="select"] [data-testid="stMarkdownContainer"],
.stApp [data-baseweb="select"] [data-testid="stMarkdownContainer"] * { color:#29233e !important; -webkit-text-fill-color:#29233e !important; opacity:1 !important; }
.stApp input::placeholder, .stApp textarea::placeholder { color:#766d81 !important; -webkit-text-fill-color:#766d81 !important; }
.stApp [data-baseweb="select"] svg { fill:#55446c !important; color:#55446c !important; }
.stApp [data-baseweb="select"] > div,
.stApp [data-baseweb="input"] > div,
.stApp textarea { background:#fff !important; border:1px solid #cfc3d3 !important; }
/* Dropdown menu is rendered in a portal */
[role="listbox"], [role="listbox"] *,
[data-baseweb="popover"] [role="option"],
[data-baseweb="popover"] [role="option"] * { color:#29233e !important; }
[data-baseweb="popover"] [role="listbox"] { background:#fff !important; }
/* Status messages: avoid white-on-pastel text */
[data-testid="stAlert"] p, [data-testid="stAlert"] span,
[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] * { color:#243b39 !important; -webkit-text-fill-color:#243b39 !important; opacity:1 !important; }
[data-testid="stAlert"] { border:1px solid #c8d6dc !important; }
/* General captions and helper text */
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stCaptionContainer"] * { color:#716579 !important; opacity:1 !important; }
/* Keep buttons readable on violet background */
.stButton > button[kind="primary"], .stDownloadButton > button { color:#fff !important; }

</style>""", unsafe_allow_html=True)

POSITIVE = [
'The interface is clear and easy to use','I love how quickly the app responds','The new design looks beautiful','The instructions were helpful and simple','Everything works perfectly for my task','The support team solved my problem quickly','This feature saves me a lot of time','I am delighted with the overall experience','The dashboard is fast and intuitive','Great improvements in the latest update','The tutorial made the process effortless','The search results are accurate and useful','I really enjoy using this tool','The setup process was smooth and easy','Excellent performance and reliable results','The layout is clean and organised','This product exceeded my expectations','The notifications are timely and helpful','I am very satisfied with this experience','The documentation is detailed and clear',
'The app is responsive and polished','The feature works exactly as expected','The workflow feels natural and simple','The results are consistently excellent','I appreciate the thoughtful design','The export works fast and reliably','The onboarding experience was fantastic','The filters make discovery effortless','The tool is powerful and easy to learn','The charts are readable and attractive']
NEGATIVE = [
'The interface is confusing and difficult to use','I hate how slowly the app responds','The new design looks terrible','The instructions were unclear and complicated','Nothing works correctly for my task','The support team ignored my problem','This feature wastes a lot of time','I am frustrated with the overall experience','The dashboard is slow and confusing','The latest update introduced serious bugs','The tutorial made the process difficult','The search results are inaccurate and useless','I regret using this tool','The setup process was broken and frustrating','Poor performance and unreliable results','The layout is cluttered and disorganised','This product failed my expectations','The notifications are late and annoying','I am very dissatisfied with this experience','The documentation is incomplete and confusing',
'The app crashes frequently','The feature fails every time','The workflow feels awkward and complicated','The results are consistently disappointing','I dislike the careless design','The export fails and freezes','The onboarding experience was awful','The filters make discovery frustrating','The tool is unreliable and hard to learn','The charts are unreadable and messy']
NEUTRAL = [
'The app was updated yesterday','The dashboard contains five charts','I opened the settings page','The report was generated at noon','The team released a new version','The menu includes three options','I uploaded a CSV file','The system records activity logs','The application has a dark mode','The feature is available on mobile','The session lasted ten minutes','The data contains several categories','I received an automated notification','The interface has a navigation sidebar','The file was saved in the downloads folder','The app requires an internet connection','The results are displayed in a table','The settings were changed this morning','The tutorial has four sections','The update was installed on Monday',
'The page includes a search bar','The dashboard refreshes every hour','The export format is CSV','The tool supports multiple languages','The screen displays a status message','The form has six required fields','The chart covers the last seven days','The service runs on a local server','The dataset has a timestamp column','The user selected the second option']
LABELS=['Negative','Neutral','Positive']
COLORS={'Negative':'#D7656D','Neutral':'#E4B45E','Positive':'#5D9B87'}

def tokenize(text):
    return re.findall(r"[a-z]+(?:'[a-z]+)?",str(text).lower())

@st.cache_resource
def train_model():
    # A transparent multinomial Naive Bayes classifier, built with NumPy.
    texts=NEGATIVE+NEUTRAL+POSITIVE
    labels=['Negative']*len(NEGATIVE)+['Neutral']*len(NEUTRAL)+['Positive']*len(POSITIVE)
    rng=np.random.default_rng(13)
    train_ids=[]; test_ids=[]
    for label in LABELS:
        ids=np.array([i for i,y in enumerate(labels) if y==label]); rng.shuffle(ids)
        train_ids.extend(ids[:24]); test_ids.extend(ids[24:])
    vocabulary=sorted({word for i in train_ids for word in tokenize(texts[i])})
    word_index={word:i for i,word in enumerate(vocabulary)}
    counts=np.ones((3,len(vocabulary)),dtype=float) # Laplace smoothing
    priors=[]
    for j,label in enumerate(LABELS):
        indices=[i for i in train_ids if labels[i]==label]
        priors.append(len(indices)/len(train_ids))
        for i in indices:
            for word,n in Counter(tokenize(texts[i])).items():
                if word in word_index: counts[j,word_index[word]]+=n
    log_likelihood=np.log(counts/counts.sum(axis=1,keepdims=True))
    log_prior=np.log(np.array(priors))
    def predict(text):
        words=Counter(tokenize(text))
        scores=log_prior.copy()
        for word,n in words.items():
            if word in word_index: scores+=n*log_likelihood[:,word_index[word]]
        scaled=np.exp(scores-scores.max()); probs=scaled/scaled.sum()
        return LABELS[int(np.argmax(probs))],probs
    actual=[labels[i] for i in test_ids]
    predicted=[predict(texts[i])[0] for i in test_ids]
    cm=pd.crosstab(pd.Categorical(actual,categories=LABELS),pd.Categorical(predicted,categories=LABELS),dropna=False)
    cm.index=LABELS;cm.columns=LABELS
    accuracy=float(np.mean(np.array(actual)==np.array(predicted)))
    return predict,accuracy,cm,len(train_ids),len(test_ids),len(vocabulary),word_index,log_likelihood

predict,accuracy,cm,train_size,test_size,vocab_size,word_index,log_likelihood=train_model()

def classify(text):
    label,probs=predict(text)
    known=[w for w in tokenize(text) if w in word_index]
    return label,probs,len(known)

def header(kicker, title, subtitle):
    st.markdown(f'<div class="hero"><div class="kicker">{kicker}</div><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)


def kpi(label, value):
    st.markdown(f'<div class="kpi"><div class="lab">{html.escape(str(label))}</div><div class="num">{html.escape(str(value))}</div></div>', unsafe_allow_html=True)


def plot_style(fig, height=340):
    fig.update_layout(height=height, paper_bgcolor='#ffffff', plot_bgcolor='#ffffff',
        font=dict(family='DM Sans', color='#51465e'),
        margin=dict(l=20, r=20, t=35, b=20),
        xaxis=dict(gridcolor='#f0eaf1'), yaxis=dict(gridcolor='#f0eaf1'))
    return fig


def probability_chart(probs):
    fig = px.bar(x=LABELS, y=probs, color=LABELS, color_discrete_map=COLORS,
        labels={'x':'Sentiment', 'y':'Model probability'}, text=[f'{x*100:.1f}%' for x in probs])
    fig.update_traces(marker_line_width=0, textposition='outside')
    fig.update_layout(showlegend=False, yaxis_range=[0,1.12])
    return plot_style(fig, 315)


st.markdown('<div class="topbar"><div class="brand">✳ PULSE<span style="color:#e98781">.</span></div><div class="top-tag">FEEDBACK INTELLIGENCE STUDIO &nbsp; / &nbsp; DAY 13</div></div>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown('## ✳ PULSE.')
    st.caption('YOUR TEXT INTELLIGENCE WORKSPACE')
    st.divider()
    page = st.radio('EXPLORE', ['Text Studio', 'Batch Analyzer', 'Model Diagnostics', 'Methodology'])
    st.divider()
    st.markdown('**ENGINE STATUS**')
    st.success('● Model ready')
    st.caption('Offline inference · NumPy Naive Bayes · No API key')
    st.caption('Educational prototype · 90 synthetic labelled samples')

if page == 'Text Studio':
    header('01 / TEXT INTELLIGENCE', 'Understand the feeling behind the words.',
        'Paste a review or choose an example. Explore its predicted sentiment, probability distribution, and the evidence available to the model.')
    left, right = st.columns([1.15, 0.85], gap='large')
    with left:
        st.markdown('<div class="section">Your feedback workspace</div>', unsafe_allow_html=True)
        examples = ['Write my own', 'The interface is beautiful and very easy to use',
            'The app is slow and crashes frequently', 'The dashboard contains five charts']
        example = st.selectbox('Choose an example', examples)
        user_text = st.text_area('Feedback to analyse', value='' if example == 'Write my own' else example,
            height=175, placeholder='Write or paste a short review here...')
        st.caption(f'{len(user_text)} characters · Text is processed in this application')
    with right:
        st.markdown('<div class="section">Sentiment snapshot</div>', unsafe_allow_html=True)
        if user_text.strip():
            label, probs, known = classify(user_text)
            st.markdown(f'<div class="sentiment"><div class="small">PREDICTED SENTIMENT</div><div class="big">{label}</div><div class="desc">Top model probability: {max(probs)*100:.1f}% · Recognised tokens: {known}</div></div>', unsafe_allow_html=True)
            if known == 0:
                st.warning('No input words occur in the training vocabulary. This prediction is not meaningful.')
        else:
            st.markdown('<div class="sentiment"><div class="small">AWAITING INPUT</div><div class="big">Your result</div><div class="desc">Your sentiment analysis will appear here.</div></div>', unsafe_allow_html=True)
    if user_text.strip():
        st.markdown('<div class="section">Probability breakdown</div>', unsafe_allow_html=True)
        st.plotly_chart(probability_chart(probs), use_container_width=True)
        st.markdown('<div class="note">Probabilities are not calibrated confidence estimates. This small educational model can misclassify sarcasm, unfamiliar words and mixed sentiment.</div>', unsafe_allow_html=True)
    else:
        st.info('Enter a message or select a sample to start analysing.')

elif page == 'Batch Analyzer':
    header('02 / BATCH INTELLIGENCE', 'Turn many opinions into one clear picture.',
        'Upload feedback, classify the text, inspect sentiment patterns and export the annotated dataset.')
    upload = st.file_uploader('Upload a CSV file', type=['csv'])
    if upload is not None:
        try:
            df = pd.read_csv(upload)
        except Exception as exc:
            st.error(f'Unable to read CSV: {exc}')
            st.stop()
    else:
        df = pd.DataFrame({'feedback': POSITIVE[:10] + NEUTRAL[:10] + NEGATIVE[:10]})
        st.caption('Showing the built-in demonstration feedback dataset.')
    if df.empty:
        st.warning('The uploaded dataset is empty.')
        st.stop()
    col1, col2 = st.columns(2)
    with col1:
        column = st.selectbox('Text column', df.columns.tolist())
    with col2:
        max_rows = st.slider('Rows to analyse', 1, min(len(df),5000), min(len(df),500))
    result = df.head(max_rows).copy()
    outputs = [classify(t) for t in result[column].fillna('').astype(str)]
    result['predicted_sentiment'] = [x[0] for x in outputs]
    result['top_probability'] = [round(float(max(x[1])),4) for x in outputs]
    result['recognised_tokens'] = [x[2] for x in outputs]
    c1,c2,c3,c4 = st.columns(4)
    with c1: kpi('Messages analysed', len(result))
    with c2: kpi('Positive', int((result.predicted_sentiment=='Positive').sum()))
    with c3: kpi('Neutral', int((result.predicted_sentiment=='Neutral').sum()))
    with c4: kpi('Negative', int((result.predicted_sentiment=='Negative').sum()))
    st.markdown('<div class="section">Sentiment composition</div>', unsafe_allow_html=True)
    counts = result.predicted_sentiment.value_counts().reindex(LABELS,fill_value=0).reset_index()
    counts.columns = ['Sentiment','Count']
    fig = px.bar(counts, x='Sentiment', y='Count', color='Sentiment', color_discrete_map=COLORS, text='Count')
    fig.update_layout(showlegend=False)
    st.plotly_chart(plot_style(fig), use_container_width=True)
    st.markdown('<div class="section">Analysed feedback</div>', unsafe_allow_html=True)
    st.dataframe(result, use_container_width=True, hide_index=True)
    st.download_button('Download analysed CSV', result.to_csv(index=False).encode('utf-8'),
        'pulse_analysed_feedback.csv','text/csv',use_container_width=True)

elif page == 'Model Diagnostics':
    header('03 / MODEL INSIGHTS', 'A transparent view of the intelligence.',
        'Explore the model’s held-out evaluation, learned vocabulary and prediction patterns.')
    c1,c2,c3,c4 = st.columns(4)
    with c1: kpi('Held-out accuracy', f'{accuracy*100:.1f}%')
    with c2: kpi('Training examples', train_size)
    with c3: kpi('Test examples', test_size)
    with c4: kpi('Vocabulary terms', vocab_size)
    st.markdown('<div class="section">Confusion matrix</div>', unsafe_allow_html=True)
    fig = px.imshow(cm.values, x=LABELS, y=LABELS, text_auto=True,
        color_continuous_scale=['#fff2eb','#cfb6e9','#7850a7'],
        labels={'x':'Predicted','y':'Actual','color':'Count'})
    st.plotly_chart(plot_style(fig,420), use_container_width=True)
    st.caption('The 18 held-out examples come from a tiny hand-written synthetic dataset. Accuracy does not demonstrate real-world generalisation.')
    st.markdown('<div class="section">Most distinctive learned words</div>', unsafe_allow_html=True)
    words = list(word_index.keys())
    for i,label in enumerate(LABELS):
        other = np.mean(np.delete(log_likelihood,i,axis=0),axis=0)
        top = np.argsort(log_likelihood[i]-other)[-8:][::-1]
        st.markdown(f'**{label}:** ' + ' · '.join(html.escape(words[j]) for j in top))

else:
    header('04 / BEHIND THE MODEL', 'Intelligence you can understand.',
        'A reproducible sentiment classification baseline built from scratch with NumPy.')
    st.markdown('<div class="section">How PULSE works</div>', unsafe_allow_html=True)
    for title, body in [
        ('01 · Prepare the examples','90 hand-written sentences across Positive, Neutral and Negative classes.'),
        ('02 · Split the dataset','24 training and 6 test examples per class.'),
        ('03 · Tokenise','Convert text to lowercase word tokens and count occurrences.'),
        ('04 · Train Naive Bayes','Estimate word likelihoods with Laplace smoothing and class priors.'),
        ('05 · Predict','Combine log probabilities and normalise the scores.'),
        ('06 · Evaluate','Inspect accuracy and a confusion matrix on held-out examples.')]:
        st.markdown(f'<div class="card" style="margin-bottom:12px"><b>{title}</b><p style="color:#776e80;margin:9px 0 0">{body}</p></div>', unsafe_allow_html=True)
    st.warning('Educational baseline only. Not validated for real-world or high-stakes decisions. Model probabilities are uncalibrated.')

st.divider()
st.caption('PULSE  /  FEEDBACK INTELLIGENCE STUDIO  /  DAY 13 OF 60')
