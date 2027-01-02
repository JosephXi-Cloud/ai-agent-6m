day04： 先 load_dotenv() 加载 .env，再用 os.getenv("GREETING_NAME") 取值，最后打印；.env 因为存密钥被 .gitignore 忽略。
day05： requests.get 传网址和 timeout，拿回响应；status_code 看是否 200；r.json() 转成字典，再用方括号取 slideshow 里的 title。
异常与重试： while attempt < 3 最多循环 3 次；失败进 except，attempt += 1；成功靠 break 退出；3 次都失败后 if attempt == 3 打印“放弃”。