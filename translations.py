"""Shared UI copy; UI language and corpus language are independent."""
UI_LANGS = {'ko':'한국어', 'zh':'中文', 'ja':'日本語', 'en':'English'}
KEYS = 'search subtitle help privacy terms license changelog feedback speaker target expression corpus required optional swap spoilers results more context context_more line branch unnamed loading failed no_results broaden retry search_error long_query count search_pair search_solo choose empty_speaker update_ready update_later update_now update_hint back ui_language dark light'.split()
ROWS = {'ko': ['대사 검색', '명일방주 대사 검색', '사용 설명서', '개인정보', '이용안내', '라이선스', '패치 노트', '피드백 보내기', '말하는 인물', '대사에서 찾을 인물', '대사 속 표현', '대사 언어', '필수', '선택', '두 인물 바꾸기', '중국 서버 선행 스토리 포함', '검색 결과', '대사 더 보기', '앞뒤 문맥', '문맥 더 보기', '원본 {n}행', '분기', '이름 없음', '검색 중…', '요청을 처리하지 못했습니다. 다시 시도하세요.', '조건에 맞는 대사가 없습니다.', '찾을 인물이나 표현을 지워 다시 검색하세요.', '검색 버튼을 눌러 다시 시도하세요.', '말하는 인물을 입력하세요.', '검색어가 너무 깁니다.', '{n}개 대사', '{a} → {b}', '{a}의 전체 대사', '이름 검색', '말하는 인물', '새로운 버전의 웹사이트가 출시되었습니다.', '나중에 다시 알림', '지금 업데이트', '30분 후 다시 알려드립니다.', '대사 검색으로', '화면 언어', '다크 모드', '라이트 모드'], 'en': ['Dialogue search', 'Arknights dialogue search', 'User guide', 'Privacy', 'Terms', 'License', 'Changelog', 'Feedback', 'Speaker', 'Character mentioned', 'Words in dialogue', 'Dialogue language', 'Required', 'Optional', 'Swap characters', 'Include CN advance stories', 'Search results', 'Load more', 'Surrounding dialogue', 'Expand context', 'Source line {n}', 'Branch', 'Unnamed', 'Searching…', 'Request failed. Please try again.', 'No matching dialogue.', 'Clear the mentioned character or phrase and search again.', 'Press Search to try again.', 'Enter a speaker.', 'Search text is too long.', '{n} lines', '{a} → {b}', 'All dialogue by {a}', 'Search names', 'Speaker', 'A new version of the website is available.', 'Remind me later', 'Update now', 'Remind me again in 30 minutes.', 'Back to search', 'Interface language', 'Dark mode', 'Light mode'], 'zh': ['台词搜索', '明日方舟台词搜索', '使用说明', '隐私', '使用条款', '许可', '更新日志', '反馈', '说话角色', '台词中提及的角色', '台词中的词句', '台词语言', '必填', '选填', '交换角色', '包含国服先行剧情', '搜索结果', '加载更多', '前后台词', '展开更多上下文', '原文件第 {n} 行', '分支', '未署名', '搜索中…', '请求失败，请重试。', '没有匹配的台词。', '清除提及的角色或词句后重新搜索。', '点击搜索重试。', '请输入说话角色。', '搜索内容过长。', '{n} 条台词', '{a} → {b}', '{a}的全部台词', '搜索角色名', '说话角色', '网站已有新版本。', '稍后提醒', '立即更新', '30 分钟后再次提醒。', '返回搜索', '界面语言', '深色模式', '浅色模式'], 'ja': ['台詞検索', 'アークナイツ台詞検索', '使い方', 'プライバシー', '利用案内', 'ライセンス', '更新履歴', 'フィードバック', '話す人物', '台詞に登場する人物', '台詞内の語句', '台詞の言語', '必須', '任意', '人物を入れ替え', '中国サーバー先行ストーリーを含む', '検索結果', 'さらに表示', '前後の台詞', '文脈をさらに表示', '原文 {n} 行目', '分岐', '名前なし', '検索中…', 'リクエストに失敗しました。再試行してください。', '該当する台詞はありません。', '登場人物や語句を消して再検索してください。', '検索ボタンで再試行してください。', '話す人物を入力してください。', '検索語句が長すぎます。', '{n} 件の台詞', '{a} → {b}', '{a}の全台詞', '人物名を検索', '話す人物', '新しいバージョンが公開されました。', '後で通知', '今すぐ更新', '30分後に再通知します。', '検索に戻る', '表示言語', 'ダークモード', 'ライトモード']}
STRINGS = {lang:dict(zip(KEYS, row, strict=True)) for lang,row in ROWS.items()}
EXTRA = {
 'ko': {'no_parallel':'같은 줄 위치의 다른 언어 후보가 없습니다.','retry_action':'다시 시도','source_line':'원본 행','close':'닫기','source_details':'대사 정보','source_file':'원본 파일','source_revision':'원본 버전','source':'제공처','main_branch':'기본 분기','branch_hint':'앞뒤 문맥에는 서로 다른 분기의 대사가 섞일 수 있습니다. 분기 정보를 함께 확인하세요.','story_filter':'스토리 파일','all_stories':'전체 스토리','story_count':'{path} · {n}개'},
 'en': {'no_parallel':'No same-line candidates in other languages.','retry_action':'Retry','source_line':'Source line','close':'Close','source_details':'Dialogue details','source_file':'Source file','source_revision':'Source revision','source':'Provider','main_branch':'Main branch','branch_hint':'Adjacent lines may belong to different branches. Check the branch details when interpreting context.','story_filter':'Story file','all_stories':'All stories','story_count':'{path} · {n} lines'},
 'zh': {'no_parallel':'没有其他语言的同行候选。','retry_action':'重试','source_line':'原文件行号','close':'关闭','source_details':'台词信息','source_file':'原始文件','source_revision':'原始版本','source':'提供方','main_branch':'主分支','branch_hint':'相邻台词可能属于不同分支。解读上下文时请确认分支信息。','story_filter':'剧情文件','all_stories':'全部剧情','story_count':'{path} · {n} 条'},
 'ja': {'no_parallel':'同じ行位置の他言語候補はありません。','retry_action':'再試行','source_line':'原文の行番号','close':'閉じる','source_details':'台詞情報','source_file':'原文ファイル','source_revision':'原文の版','source':'提供元','main_branch':'基本分岐','branch_hint':'隣接する台詞が別の分岐に属する場合があります。文脈を読む際は分岐情報も確認してください。','story_filter':'ストーリーファイル','all_stories':'すべてのストーリー','story_count':'{path} · {n} 件'}
}
SEARCH_EXTRA = {
 'ko': {'speaker_optional':'말하는 인물 · 선택','target_optional':'대사에서 찾을 인물 · 선택','expression':'대사 속 단어나 문구','search_error':'인물이나 대사 속 표현을 입력하세요.','search_keyword':'“{q}” 포함 대사','search_mention':'{b} 이름이 포함된 대사'},
 'en': {'speaker_optional':'Speaker · optional','target_optional':'Character mentioned · optional','expression':'Word or phrase in dialogue','search_error':'Enter a character or a word in dialogue.','search_keyword':'Dialogue containing “{q}”','search_mention':'Dialogue mentioning {b}'},
 'zh': {'speaker_optional':'说话角色 · 选填','target_optional':'台词中提及的角色 · 选填','expression':'台词中的词语或句子','search_error':'请输入角色或台词中的词句。','search_keyword':'包含“{q}”的台词','search_mention':'提及{b}姓名的台词'},
 'ja': {'speaker_optional':'話す人物 · 任意','target_optional':'台詞に登場する人物 · 任意','expression':'台詞内の単語やフレーズ','search_error':'人物または台詞内の語句を入力してください。','search_keyword':'「{q}」を含む台詞','search_mention':'{b}の名前を含む台詞'}
}
for lang,values in SEARCH_EXTRA.items(): EXTRA[lang].update(values)
for lang,values in EXTRA.items(): STRINGS[lang].update(values)
def tr(lang, key, **values):
    return STRINGS[lang][key].format(**values)

for lang, label in {"ko":"상대 발화가 가까운 결과", "en":"Nearby turn by the other character", "ja":"相手の発言が近くにある結果", "zh":"附近有对方发言的结果"}.items():
    STRINGS[lang]["nearby_turns"] = label

for lang, label in {"ko":"검색 입력 초기화", "en":"Clear search inputs", "ja":"検索入力をクリア", "zh":"清空搜索内容"}.items():
    STRINGS[lang]["reset_search"] = label

for lang, placeholders in {
    "ko": ("검색할 대사 혹은 단어를 입력하세요.", "화자를 입력하세요.", "청자를 입력하세요."),
    "en": ("Enter dialogue or a word to search.", "Enter the speaker.", "Enter the listener."),
    "ja": ("検索する台詞や単語を入力してください。", "話し手を入力してください。", "聞き手を入力してください。"),
    "zh": ("请输入要搜索的台词或词语。", "请输入说话者。", "请输入听话者。"),
}.items():
    STRINGS[lang].update(zip(("query_placeholder", "speaker_placeholder", "target_placeholder"), placeholders, strict=True))

for lang, label in {"ko":"입력 지우기", "en":"Clear inputs", "ja":"入力をクリア", "zh":"清空输入"}.items():
    STRINGS[lang]["clear_inputs"] = label

COMPARISON_COPY = {
    'ko': {'compare_mode':'원문·번역 대조','translation_language':'함께 볼 번역 언어','original_text':'원문','translation_unavailable':'이 언어의 번역 파일이 없습니다.','translation_unverified':'대응 대사를 확인하지 못했습니다.','alignment_method':'번역 대응 기준','alignment_structure':'명령·분기 구조와 대사 순서 일치','search_original':'중국어 원문에서 검색'},
    'en': {'compare_mode':'Original & translation','translation_language':'Translation language','original_text':'Original','translation_unavailable':'No translation file is available in this language.','translation_unverified':'Corresponding dialogue could not be verified.','alignment_method':'Alignment method','alignment_structure':'Matching command/branch structure and dialogue order','search_original':'Search the Chinese original'},
    'ja': {'compare_mode':'原文・訳文を比較','translation_language':'一緒に表示する翻訳言語','original_text':'原文','translation_unavailable':'この言語の翻訳ファイルはありません。','translation_unverified':'対応する台詞を確認できませんでした。','alignment_method':'訳文の対応基準','alignment_structure':'命令・分岐構造と台詞順序の一致','search_original':'中国語の原文で検索'},
    'zh': {'compare_mode':'原文与译文对照','translation_language':'对照译文语言','original_text':'原文','translation_unavailable':'暂无该语言的翻译文件。','translation_unverified':'无法确认对应台词。','alignment_method':'译文对应依据','alignment_structure':'命令、分支结构及台词顺序一致','search_original':'搜索中文原文'},
}
for lang, values in COMPARISON_COPY.items():
    STRINGS[lang].update(values)

for lang, text in {"ko":"중국어 원문 파일이 없습니다.", "en":"No Chinese original file is available.", "ja":"中国語原文のファイルはありません。", "zh":"缺少中文原文文件。"}.items():
    STRINGS[lang]["original_unavailable"] = text


for _ui, _copy in {
    "ko": "페이지 언어의 대응 대사를 확인하지 못해 검색된 언어로 표시합니다.",
    "en": "No verified line in the page language; showing the matched language.",
    "ja": "ページ言語の対応を確認できないため、検索で見つかった言語を表示しています。",
    "zh": "未能确认页面语言的对应台词，现显示匹配语言。",
}.items():
    STRINGS[_ui]["main_language_missing"] = _copy

for _ui, _text in {
    "ko": "검색한 인물의 이름·별칭 일치",
    "en": "Matching character name or registered alias",
    "ja": "検索した人物名・登録別名の一致",
    "zh": "匹配搜索角色的姓名或已登记别名",
}.items():
    STRINGS[_ui]["name_match"] = _text


for lang, values in {
    "ko": ("제삼자 언급 후보만", "주변 대화 인물 · 선택", "주변 발화를 기준으로 찾은 후보입니다. 실제 청자와 지칭은 앞뒤 문맥에서 확인하세요.", "제삼자 검색에는 서로 다른 화자와 언급 인물이 필요합니다."),
    "en": ("Third-party mention candidates", "Surrounding speaker · optional", "Candidates based on nearby turns. Check context to establish the addressee and reference.", "Third-party search requires distinct speaker and mentioned character."),
    "ja": ("第三者への言及候補のみ", "周辺の発言者・任意", "周辺の発言に基づく候補です。実際の聞き手と言及先は文脈で確認してください。", "異なる話し手と言及対象を指定してください。"),
    "zh": ("仅第三方提及候选", "附近发言角色·选填", "候选基于附近发言。请结合上下文确认实际听话者和指代。", "请指定不同的说话角色和提及角色。"),
}.items():
    STRINGS[lang].update(zip(("third_party", "interlocutor", "mention_hint", "mention_error"), values, strict=True))


for lang, values in {
    "ko": ("선택지 · 화자 미확인", "원문 유형", "여러 선택지는 서로 다른 선택 항목입니다. 한 인물이 연달아 말한 대사나 박사의 발화로 확정하지 않습니다.", "주변 인물 조건 없이 검색", "현재 조건에 맞는 용례를 찾지 못했습니다. 주변 인물은 가까운 명시적 발화만 확인하므로 선택지나 더 먼 대화는 빠질 수 있습니다. 주변 인물 조건만 풀고 앞뒤 문맥을 확인할 수 있습니다."),
    "en": ("Choice · speaker unverified", "Source row type", "Multiple options are alternatives, not consecutive speech. They are not automatically attributed to the Doctor.", "Search without surrounding speaker", "No lines match these conditions. The surrounding-speaker condition checks nearby explicit turns, so choices and more distant turns may be missed. Remove only this condition to inspect the surrounding context."),
    "ja": ("選択肢・話者未確認", "原文の種類", "複数の選択肢は別々の候補であり、連続した発言ではありません。ドクターの発言とは自動判定しません。", "周辺の発言者の条件を外して検索", "現在の条件に一致する用例がありません。周辺の発言者は近くの明示的な発言で確認するため、選択肢や離れた発言は漏れる場合があります。この条件だけを外して文脈を確認できます。"),
    "zh": ("选项·说话者未确认", "原文类型", "多个选项是不同的选择，不是连续发言，也不会自动归为博士的台词。", "移除附近发言角色条件后搜索", "未找到符合当前条件的用例。附近发言角色条件仅核对附近的明确发言，因此可能遗漏选项或较远的发言。可仅移除此条件后查看上下文。"),
}.items():
    STRINGS[lang].update(zip(("choice_unknown", "row_kind", "choice_hint", "relax_interlocutor", "surrounding_empty"), values, strict=True))


# Describe the user's task rather than the internal candidate classification.
for lang, values in {
    "ko": ("다른 사람에게 언급", "대화 상대 · 선택", "가까운 발화를 기준으로 찾습니다. 정확한 대화 관계는 앞뒤 문맥에서 확인하세요.", "말하는 인물과 언급되는 인물을 다르게 입력하세요.", "언급되는 인물 (예: Mon3tr)", "대화 상대 · 선택 (예: 박사)"),
    "en": ("Mentioned to someone else", "Conversation partner · optional", "Matches use nearby turns. Check the surrounding context to confirm who is speaking to whom.", "Enter different speaking and mentioned characters.", "Character mentioned (e.g. Mon3tr)", "Conversation partner · optional (e.g. Doctor)"),
    "ja": ("別の相手に言及", "会話相手・任意", "近くの発言をもとに探します。実際の会話関係は前後の文脈で確認してください。", "話し手と言及される人物は別々に指定してください。", "言及される人物（例：Mon3tr）", "会話相手・任意（例：ドクター）"),
    "zh": ("向其他人提及", "对话对象·选填", "根据附近发言查找。请结合前后文确认实际对话关系。", "请分别填写不同的说话角色和提及角色。", "提及的角色（如 Mon3tr）", "对话对象·选填（如 博士）"),
}.items():
    STRINGS[lang].update(zip(("third_party", "interlocutor", "mention_hint", "mention_error", "mentioned_placeholder", "interlocutor_placeholder"), values, strict=True))


for lang, values in {
    "ko": ("대사 또는 단어 · 선택", "말하는 인물을 입력하세요.", "언급되는 인물을 입력하세요. 예: Mon3tr", "대화 상대는 말하는 인물·언급되는 인물과 다르게 입력하세요."),
    "en": ("Words or phrase · optional", "Enter the speaking character.", "Enter the character mentioned, e.g. Mon3tr.", "Use a conversation partner different from both the speaker and the mentioned character."),
    "ja": ("台詞や単語・任意", "話し手を入力してください。", "言及される人物を入力してください。例：Mon3tr", "会話相手は話し手・言及される人物と別々に指定してください。"),
    "zh": ("台词或词语·选填", "请输入说话角色。", "请输入提及角色，如 Mon3tr。", "对话对象须与说话角色、提及角色不同。"),
}.items():
    STRINGS[lang].update(zip(("query_placeholder", "speaker_required", "mentioned_required", "partner_distinct"), values, strict=True))

# Reference research uses the same target/speaker fields and context/source UI.
for lang, values in {
    "ko": ("검색 방식", "대사·이름 검색", "호칭·지칭 찾기", "호칭·지칭 대상", "말하는 인물 · 선택", "누구를 어떻게 부르는지 찾을 인물을 입력하세요.", "{b}의 호칭·지칭 후보", "이름이 나온 대사와 같은 분기의 가까운 발화에서 지칭 표현을 찾습니다. 대상 연결은 추정이며, 확정된 호칭 목록이 아닙니다. 문맥을 확인하세요.", "지칭 표현 후보", "같은 대사의 이름", "가까운 대사의 이름", "가까운 대상 인물의 발화", "연결 근거 · {basis} · {n}행", "호칭·지칭 후보가 없습니다. 표현을 직접 입력하거나 대사·이름 검색으로 범위를 넓혀보세요."),
    "en": ("Search mode", "Dialogue / names", "Find forms of reference", "Character being referred to", "Speaking character · optional", "Enter the character whose forms of reference you want to explore.", "Forms of reference to {b} · candidates", "Find expressions near names or the character's turns within the same branch. Referent links are inferred candidates, not confirmed forms of address. Check the context.", "Reference candidate", "Name in this line", "Name in a nearby line", "Nearby turn by the target", "Evidence · {basis} · line {n}", "No reference candidates. Enter a specific expression or broaden with dialogue / name search."),
    "zh": ("搜索方式", "台词·姓名搜索", "查找称呼与指称", "被称呼或指称的角色", "说话角色·选填", "请输入想了解其称呼与指称的角色。", "{b}的称呼与指称候选", "在同一分支的姓名或目标发言附近查找指称表达。指向关系仅为推测候选，并非已确认称呼，请结合上下文判断。", "指称表达候选", "本句姓名", "附近台词的姓名", "目标角色附近的发言", "关联依据 · {basis} · 第{n}行", "没有指称候选。可输入具体表达，或使用台词·姓名搜索扩大范围。"),
    "ja": ("検索方法", "台詞・名前検索", "呼称・指示表現を探す", "呼称・指示の対象人物", "話す人物・任意", "呼称や指示表現を調べたい人物を入力してください。", "{b}の呼称・指示表現候補", "同じ分岐内の名前や対象人物の発言に近い指示表現を探します。対象との関連は推測候補で、確定した呼称ではありません。前後の文脈を確認してください。", "指示表現候補", "同じ台詞内の名前", "近くの台詞内の名前", "対象人物の近くの発言", "関連の根拠・{basis}・{n}行目", "候補がありません。具体的な表現を入力するか、台詞・名前検索で範囲を広げてください。"),
}.items():
    STRINGS[lang].update(zip(("search_mode", "dialogue_mode", "reference_mode", "reference_target", "reference_speaker", "reference_required", "reference_title", "reference_hint", "reference_candidate", "same_line_name", "nearby_name", "nearby_turn", "reference_evidence", "reference_empty"), values, strict=True))

for lang, values in {
    "ko": ("출처 확인 용례", "뒤따르는 발화의 원문 초상화 지정", "호칭·지칭 표현 · 대상 연결 근거 확인 필요"),
    "en": ("Source-checked occurrence", "Portrait identity in the following response", "Reference expression · inspect the evidence for its referent"),
    "zh": ("已核对出处的用例", "随后发言的原文立绘身份", "称呼或指称表达·请查看对象关联依据"),
    "ja": ("出典確認済みの用例", "続く発言の原文立ち絵指定", "呼称・指示表現・対象との関連根拠を確認してください"),
}.items():
    STRINGS[lang].update(zip(("reference_documented", "portrait_response", "reference_span"), values, strict=True))

for lang, values in {
    "ko": ("근거 초상화 ID", "원문 초상화 지정 행"),
    "en": ("Evidence portrait ID", "Portrait command source line"),
    "zh": ("依据立绘 ID", "原文立绘指定行"),
    "ja": ("根拠の立ち絵 ID", "原文立ち絵指定行"),
}.items():
    STRINGS[lang].update(zip(("reference_portrait", "reference_evidence_line"), values, strict=True))

for lang, values in {
    "ko": ("캐릭터 음성 대사", "{name} 음성 대사", "캐릭터 음성 대사표의 텍스트를 비교할 수 있습니다.", "이 언어의 대사 자료가 없습니다.", "다른 언어와 출처"),
    "en": ("Character voice lines", "{name} voice lines", "Compare the text from the character voice-line tables.", "No line is available in this language.", "Other languages and sources"),
    "zh": ("角色语音台词", "{name}的语音台词", "可对照角色语音台词表中的文本。", "暂无此语言的台词。", "其他语言和来源"),
    "ja": ("キャラクターボイス台詞", "{name}のボイス台詞", "キャラクターボイスの台詞表を言語別に比較できます。", "この言語の台詞はありません。", "他の言語と出典"),
}.items():
    STRINGS[lang].update(zip(("character_voice", "character_voice_link", "character_voice_description", "character_voice_unavailable", "character_voice_sources"), values, strict=True))

for lang, values in {
    "ko": ("인물 자료", "{name} 인물 자료", "녹음 언어와 성우", "인물 프로필", "이 언어의 원본에 자료가 없습니다.", "성우명 미기재", "중국어(표준어)", "일본어", "한국어", "영어"),
    "en": ("Character reference", "{name} character reference", "Recording languages and cast", "Character profile", "The source table has no entry for this language.", "Cast unlisted", "Mandarin Chinese", "Japanese", "Korean", "English"),
    "zh": ("角色资料", "{name}的角色资料", "录音语言与配音演员", "角色档案", "该语言的原始表中没有相关资料。", "未标注配音演员", "普通话", "日语", "韩语", "英语"),
    "ja": ("人物資料", "{name}の人物資料", "収録言語と声優", "人物ファイル", "この言語の原文に資料がありません。", "声優名の記載なし", "中国語（普通話）", "日本語", "韓国語", "英語"),
}.items():
    STRINGS[lang].update(zip(("character_reference", "character_reference_link", "character_recordings", "character_profile", "character_reference_unavailable", "character_cast_unavailable", "recording_CN_MANDARIN", "recording_JP", "recording_KR", "recording_EN"), values, strict=True))

for code, labels in {
    "RUS": ("러시아어", "Russian", "俄语", "ロシア語"),
    "ITA": ("이탈리아어", "Italian", "意大利语", "イタリア語"),
    "SPA": ("스페인어", "Spanish", "西班牙语", "スペイン語"),
    "CN_TOPOLECT": ("중국어 방언", "Chinese regional speech", "汉语方言", "中国語の方言"),
    "LINKAGE": ("컬래버레이션 음성 세트", "Collaboration voice set", "联动语音组", "コラボボイスセット"),
    "FRE": ("프랑스어", "French", "法语", "フランス語"),
    "GER": ("독일어", "German", "德语", "ドイツ語"),
}.items():
    for lang, label in zip(("ko", "en", "zh", "ja"), labels, strict=True):
        STRINGS[lang][f"recording_{code}"] = label

for lang, values in {
    "ko": ("음성 대사에서 찾기", "조건 지우기", "네 언어의 제목·본문, 해금 안내, 원본 ID에서 찾습니다.", "검색 결과 {n}건", "일치하는 음성 대사가 없습니다."),
    "en": ("Find within voice lines", "Clear filter", "Search titles, text, unlock notes and source IDs across all four languages.", "{n} matching lines", "No matching voice lines."),
    "zh": ("在语音台词中查找", "清除筛选", "可检索四种语言的标题、正文、解锁说明和原始 ID。", "找到 {n} 条台词", "没有匹配的语音台词。"),
    "ja": ("ボイス台詞内を検索", "絞り込みを解除", "4言語のタイトル・本文・解放条件の説明・原文IDから検索できます。", "該当 {n} 件", "該当するボイス台詞はありません。"),
}.items():
    STRINGS[lang].update(zip(("voice_search_label", "voice_search_clear", "voice_search_hint", "voice_result_count", "voice_search_empty"), values, strict=True))

for lang, values in {
    "ko": ("대사 링크 복사", "비교표 복사", "복사했어요.", "선택된 내용을 직접 복사하세요."),
    "en": ("Copy voice-line link", "Copy comparison table", "Copied.", "Copy the selected text manually."),
    "zh": ("复制台词链接", "复制对照表", "已复制。", "请手动复制选中的内容。"),
    "ja": ("台詞リンクをコピー", "対照表をコピー", "コピーしました。", "選択された内容を手動でコピーしてください。"),
}.items():
    STRINGS[lang].update(zip(("voice_copy_link", "voice_copy_table", "voice_copy_success", "voice_copy_manual"), values, strict=True))

for lang, label in {
    "ko": "TLVR 음성 아카이브 열기",
    "en": "Open TLVR voice archive",
    "zh": "打开 TLVR 语音档案",
    "ja": "TLVRボイスアーカイブを開く",
}.items():
    STRINGS[lang]["voice_archive_link"] = label

for lang, label in {
    "ko": "PRTS에서 듣기",
    "en": "Listen on PRTS",
    "zh": "在 PRTS 收听",
    "ja": "PRTSで聴く",
}.items():
    STRINGS[lang]["prts_voice_link"] = label

for lang, values in {
    "ko": ("내 음원 열기", "이 대사에 놓고 비교할 파일을 선택하세요. 파일은 브라우저에서만 열립니다.", "비교할 파일", "음원 닫기", "내 음원 재생", "지원되는 음원 파일을 선택하세요.", "이 파일을 재생할 수 없습니다."),
    "en": ("Open my audio", "Use your files to compare this line. They stay in your browser.", "Recording to compare", "Close audio", "Play my audio", "Choose a supported audio file.", "This file could not be played."),
    "zh": ("打开本地音频", "请选择要与这句台词对照的文件。文件仅在浏览器中打开。", "对照文件", "关闭音频", "播放本地音频", "请选择受支持的音频文件。", "无法播放此文件。"),
    "ja": ("ローカル音声を開く", "この台詞と照合するファイルを選択してください。ファイルはブラウザー内で開きます。", "照合するファイル", "音声を閉じる", "ローカル音声を再生", "対応する音声ファイルを選択してください。", "このファイルを再生できません。"),
}.items():
    STRINGS[lang].update(zip(("voice_local_open", "voice_local_privacy", "voice_local_select", "voice_local_clear", "voice_local_player", "voice_local_invalid", "voice_local_error"), values, strict=True))

for lang, values in {
    "ko": ["즐겨찾기","검색 기록","대사 선택","불러온 대사 전체 선택","비교표 복사","출처 포함","복사","비교표를 복사했어요.","선택된 표를 직접 복사하세요.","이 브라우저에만 저장됩니다.","저장된 항목이 없습니다.","삭제","전체 삭제","이 목록을 모두 삭제할까요?","최근 검색 20개 저장","브라우저 저장 공간을 확인하세요.","같은 조건으로 검색","즐겨찾기 100개가 찼어요. 항목을 삭제해 주세요."],
    "zh": ["收藏","搜索历史","选择台词","全选已加载的台词","复制对照表","包含出处","复制","对照表已复制。","请手动复制选中的表格。","仅保存在此浏览器中。","暂无记录。","删除","全部删除","确定清空此列表吗？","保存最近20条搜索","请检查浏览器存储空间。","重新搜索","收藏已满100条，请先删除部分内容。"],
    "ja": ["お気に入り","検索履歴","台詞を選択","読み込み済みの台詞をすべて選択","対照表をコピー","出典を含める","コピー","対照表をコピーしました。","選択した表を手動でコピーしてください。","このブラウザにのみ保存されます。","保存された項目はありません。","削除","すべて削除","このリストを空にしますか？","直近20件の検索を保存","ブラウザの保存領域を確認してください。","再検索","上限の100件に達しました。項目を削除してください。"],
    "en": ["Favorites","Recent searches","Select line","Select loaded lines","Copy comparison","Include sources","Copy","Comparison copied.","Copy the selected table manually.","Saved in this browser only.","No entries yet.","Remove","Clear all","Clear this list?","Save last 20 searches","Check browser storage.","Repeat search","100 favorites saved. Remove one to make space."],
}.items():
    STRINGS[lang].update(zip(["saved","recent","pick_line","all_lines","copy_lines","with_source","copy_now","done_copy","manual_copy","local_only","empty_book","remove_entry","clear_entries","confirm_clear","keep_history","storage_error","repeat_search","save_full"], values, strict=True))
