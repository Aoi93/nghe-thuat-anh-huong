#!/usr/bin/env python3
"""Sinh site tĩnh cho blog. Chạy: python3 build.py"""
import html, pathlib

OUT = pathlib.Path(__file__).parent
SITE = "Nghệ thuật ảnh hưởng"

BOOKS = [
 {
  "slug": "dac-nhan-tam", "title": "Đắc nhân tâm", "en": "How to Win Friends and Influence People",
  "author": "Dale Carnegie", "year": 1936, "color": "#e07a5f",
  "tagline": "Cư xử chân thành, quan tâm đến người khác để họ tự muốn hợp tác với bạn.",
  "intro": "Cuốn sách kinh điển về giao tiếp. Thông điệp chính: con người hành động vì lý do của chính họ, không phải lý do của bạn. Muốn có ảnh hưởng, hãy bắt đầu từ việc hiểu và tôn trọng họ.",
  "parts": [
   ("Phần 1. Kỹ thuật cơ bản khi ứng xử", [
     ("Đừng chỉ trích, oán trách hay phàn nàn", "Chỉ trích khiến người ta phòng thủ và tìm cách biện hộ. Hãy cố hiểu lý do đằng sau hành vi của họ thay vì phán xét."),
     ("Khen ngợi chân thành", "Nhu cầu được công nhận là một trong những nhu cầu mạnh nhất. Khen cụ thể, đúng chỗ, không nịnh bợ."),
     ("Khơi gợi mong muốn của người khác", "Nói về điều họ muốn và chỉ cho họ cách đạt được. Lợi ích của họ là thứ thuyết phục nhất."),
   ]),
   ("Phần 2. Sáu cách để được người khác yêu mến", [
     ("Quan tâm thật sự đến người khác", "Bạn kết bạn nhanh hơn khi chú ý đến họ so với khi cố khiến họ chú ý đến mình."),
     ("Mỉm cười", "Nụ cười truyền đi thông điệp thiện cảm trước cả lời nói."),
     ("Nhớ và gọi tên người đối diện", "Tên của một người là âm thanh dễ chịu nhất với chính họ."),
     ("Biết lắng nghe, khuyến khích người khác nói về mình", "Người nói nhiều thường nghĩ bạn là người trò chuyện tuyệt vời, nếu bạn thực sự lắng nghe."),
     ("Nói về điều người khác quan tâm", "Tìm ra sở thích của họ và dẫn chuyện theo hướng đó."),
     ("Làm cho người đối diện cảm thấy mình quan trọng, và làm điều đó thật lòng", "Đối xử với người khác như họ có giá trị, vì họ thực sự có."),
   ]),
   ("Phần 3. Thuyết phục người khác theo cách nghĩ của bạn", [
     ("Cách duy nhất để thắng một cuộc tranh cãi là tránh nó", "Tranh luận hiếm khi thay đổi ý kiến ai, chỉ làm cả hai thêm cố chấp."),
     ("Tôn trọng ý kiến người khác, đừng nói “bạn sai rồi”", "Nói thẳng người ta sai chạm vào lòng tự trọng và đóng cánh cửa đối thoại."),
     ("Nếu sai, hãy nhận ngay và dứt khoát", "Tự nhận lỗi trước khiến đối phương dễ mềm lại."),
     ("Bắt đầu bằng thái độ thân thiện", "Giọng điệu ban đầu quyết định cả cuộc trò chuyện."),
     ("Khiến người kia nói “vâng, vâng” ngay từ đầu", "Bắt đầu bằng những điểm hai bên đồng ý, rồi mới đến điểm khác biệt."),
     ("Để người khác nghĩ ý tưởng là của họ", "Gợi ý thay vì áp đặt. Người ta ủng hộ điều mình tự nghĩ ra."),
     ("Đặt mình vào vị trí của người khác", "Hỏi: nếu mình là họ thì mình nghĩ và cảm thấy thế nào?"),
     ("Khơi gợi những động cơ cao đẹp", "Giả định người đối diện là người tử tế, họ thường sẽ cư xử đúng như vậy."),
   ]),
   ("Phần 4. Làm người lãnh đạo", [
     ("Bắt đầu bằng lời khen và sự công nhận thật lòng", "Phê bình dễ nghe hơn khi có lời ghi nhận đi trước."),
     ("Chỉ ra lỗi sai một cách gián tiếp", "Dùng “và” thay vì “nhưng” để sửa sai mà không làm mất mặt ai."),
     ("Nói về lỗi của mình trước khi phê bình người khác", "Cho thấy bạn cũng không hoàn hảo, người nghe bớt phòng thủ."),
     ("Đặt câu hỏi thay vì ra lệnh", "Câu hỏi khuyến khích sáng tạo và tinh thần chịu trách nhiệm."),
     ("Giữ thể diện cho người khác", "Không bao giờ làm ai bẽ mặt trước đám đông."),
     ("Khen ngợi mọi tiến bộ dù nhỏ", "Hào phóng với lời khen khiến người ta cố gắng hơn nữa."),
     ("Tạo danh tiếng tốt để họ phấn đấu xứng đáng", "Gán cho họ một kỳ vọng tích cực và họ sẽ muốn sống đúng với nó."),
     ("Làm cho lỗi sai dễ sửa", "Khích lệ và tạo điều kiện để họ thấy việc cải thiện là khả thi."),
     ("Khiến người khác vui lòng làm điều bạn đề nghị", "Nêu rõ lợi ích với họ, không chỉ lợi ích của bạn."),
   ]),
  ],
  "takeaways": ["Quan tâm thật lòng quan trọng hơn mọi kỹ thuật.", "Tránh chỉ trích và tranh cãi, vì chúng gần như luôn phản tác dụng.", "Để người khác cảm thấy mình quan trọng, và nhớ rằng điều đó phải xuất phát từ sự chân thành."],
 },
 {
  "slug": "the-like-switch", "title": "The Like Switch", "en": "The Like Switch: An Ex-FBI Agent's Guide to Influencing, Attracting, and Winning People Over",
  "author": "Jack Schafer & Marvin Karlins", "year": 2015, "color": "#3d85c6",
  "tagline": "Cách tạo thiện cảm nhanh chóng, dựa trên kinh nghiệm của một cựu đặc vụ FBI chuyên phân tích hành vi.",
  "intro": "Schafer đề xuất một “công tắc” thiện cảm. Khi bạn bật nó đúng cách, người đối diện sẽ có xu hướng thích và tin bạn. Sách xoay quanh công thức tình bạn và các kỹ thuật tạo thiện cảm.",
  "parts": [
   ("Công thức tình bạn: bốn yếu tố", [
     ("Gần gũi (Proximity)", "Tiếp xúc thường xuyên trong cùng không gian khiến thiện cảm tăng lên. Hãy xuất hiện nhiều lần ở nơi người đó hay có mặt."),
     ("Tần suất (Frequency)", "Gặp nhiều lần, dù ngắn, tốt hơn gặp một lần thật dài."),
     ("Thời lượng (Duration)", "Thời gian dành cho nhau giúp mối quan hệ sâu thêm."),
     ("Cường độ (Intensity)", "Những khoảnh khắc cảm xúc mạnh, như cùng vượt khó, gắn kết rất nhanh."),
   ]),
   ("Trình tự thực hành: từ người lạ đến bạn bè", [
     ("Bước 1. Đánh giá", "Quan sát người đối diện để biết họ đang thoải mái hay phòng thủ, từ đó chọn cách tiếp cận."),
     ("Bước 2. Tạo môi trường thoải mái", "Giảm bớt cảm giác đe dọa. Bắt đầu bằng ngôn ngữ cơ thể mở, tránh cử chỉ gây căng thẳng."),
     ("Bước 3. Tạo điểm chung", "Tìm những điểm chung về sở thích, trải nghiệm, quan điểm để tạo sự kết nối."),
     ("Bước 4. Duy trì và củng cố", "Giữ cho cuộc tương tác dễ chịu, để người kia muốn tiếp tục liên lạc."),
   ]),
   ("Các kỹ thuật cụ thể", [
     ("Dấu hiệu thân thiện", "Nhướng mày nhẹ, nghiêng đầu, mỉm cười thật. Những tín hiệu này báo hiệu bạn không phải mối đe dọa."),
     ("Phản chiếu hành vi (Mirroring)", "Vô thức hay có chủ ý, người ta thích những ai giống mình. Bắt chước nhẹ nhàng tư thế, nhịp nói."),
     ("Lắng nghe chủ động", "Gật đầu, nhắc lại ý của họ, hỏi tiếp. Người ta quý người khiến họ cảm thấy được hiểu."),
     ("Khen ngợi và thể hiện sự đồng cảm", "Khen đúng chỗ, bày tỏ sự quan tâm với cảm xúc của họ."),
     ("Giúp họ cảm thấy tốt về bản thân", "Người ta thích những ai khiến họ cảm thấy mình tốt đẹp hơn."),
   ]),
   ("Lưu ý khi sử dụng", [
     ("Dùng để kết nối, không để thao túng", "Kỹ thuật chỉ bền khi đi cùng thiện chí thật sự. Nếu bị phát hiện giả tạo, thiện cảm sẽ biến mất."),
     ("Linh hoạt theo từng người", "Mỗi người có ngưỡng thoải mái khác nhau, nên cần điều chỉnh liên tục."),
   ]),
  ],
  "takeaways": ["Thiện cảm có thể được xây dựng có chủ ý, không chỉ là chuyện may rủi.", "Gần gũi, tần suất, thời lượng và cường độ là bốn đòn bẩy của tình bạn.", "Người ta thích những ai giống mình và khiến mình cảm thấy được trân trọng."],
 },
 {
  "slug": "never-split-the-difference", "title": "Never Split the Difference", "en": "Never Split the Difference: Negotiating As If Your Life Depended On It",
  "author": "Chris Voss & Tahl Raz", "year": 2016, "color": "#6a994e",
  "tagline": "Nghệ thuật đàm phán từ một cựu nhà đàm phán con tin của FBI: cảm xúc đi trước logic.",
  "intro": "Voss cho rằng con người không hoàn toàn lý trí. Đàm phán hiệu quả là hiểu cảm xúc của đối phương, khiến họ cảm thấy được thấu hiểu và tự đưa ra quyết định theo hướng bạn muốn.",
  "parts": [
   ("Nền tảng", [
     ("Đàm phán diễn ra mọi lúc", "Từ xin tăng lương, mua hàng đến chuyện gia đình, mọi cuộc trò chuyện đều có yếu tố đàm phán."),
     ("Đồng cảm chiến thuật (Tactical Empathy)", "Hiểu cảm xúc và quan điểm của đối phương, rồi cho họ thấy bạn đã hiểu. Mục đích là để họ mở lòng, không phải đồng ý với họ."),
     ("Đừng chia đôi sự khác biệt", "Thỏa hiệp ở giữa thường khiến cả hai bên đều không hài lòng. Hãy tìm giải pháp thật sự phù hợp."),
   ]),
   ("Các công cụ giao tiếp", [
     ("Phản chiếu (Mirroring)", "Lặp lại 1 đến 3 từ cuối trong câu của đối phương với giọng tò mò. Họ sẽ tự nói thêm và để lộ nhiều thông tin."),
     ("Gắn nhãn cảm xúc (Labeling)", "Nói ra điều bạn cảm nhận được: “Có vẻ như anh đang lo lắng về...”. Gọi tên cảm xúc làm giảm cường độ của nó."),
     ("Tóm tắt lại (Summarizing)", "Diễn đạt lại điều họ nói và cảm nhận để họ đáp “Đúng vậy”."),
     ("Giọng nói FM trực đêm", "Giọng trầm, chậm, ấm áp, bình tĩnh. Nó làm dịu căng thẳng và tạo cảm giác an toàn."),
   ]),
   ("Hướng đến “Đúng vậy” thay vì “Có”", [
     ("Lấy được “Đúng vậy”, không chỉ “Có”", "“Có” có thể chỉ là để kết thúc cuộc nói chuyện. “Đúng vậy” nghĩa là họ thật sự thấy mình được hiểu."),
     ("Chiến lược “Không”", "Người ta cảm thấy an toàn và có quyền kiểm soát khi được nói “Không”. Hỏi câu như “Anh có phản đối nếu...?” để họ dễ mở lòng."),
     ("Bẫy hai nghĩa của “Có”", "Phân biệt “Có” thật, “Có” đối phó và “Có” xác nhận. Chỉ tin vào cam kết rõ ràng."),
   ]),
   ("Tạo đòn bẩy và đặt mục tiêu", [
     ("Câu hỏi mở bắt đầu bằng “Thế nào” và “Cái gì”", "Chúng khiến đối phương tự suy nghĩ giải pháp. Ví dụ: “Làm thế nào tôi có thể làm được điều đó?”"),
     ("Tránh hỏi “Tại sao”", "Câu này dễ tạo cảm giác bị buộc tội và khiến họ phòng thủ."),
     ("Neo giá và con số lẻ", "Đưa ra mức giá đầu tiên có chủ đích để làm điểm neo, và dùng con số lẻ (ví dụ 37.750) cho cảm giác đã được tính toán kỹ."),
     ("Giọng điệu và ngôn ngữ cơ thể (quy tắc 7-38-55)", "Hầu hết thông điệp đến từ giọng điệu và ngôn ngữ cơ thể, không phải từ chính lời nói."),
   ]),
   ("Chuẩn bị và vận dụng", [
     ("Tìm “Thiên nga đen” (Black Swan)", "Những thông tin ẩn có thể thay đổi cục diện. Luôn đặt câu hỏi để khám phá chúng."),
     ("Chuẩn bị bảng chiến thuật", "Với mỗi cuộc đàm phán, hãy viết sẵn các nhãn, câu hỏi hiệu chỉnh, mục tiêu và giới hạn."),
   ]),
  ],
  "takeaways": ["Lắng nghe và gọi tên cảm xúc trước khi nói về nội dung.", "Dùng câu hỏi mở “thế nào/cái gì” để đẩy bài toán sang phía đối phương.", "Đừng sợ chữ “Không”, nó là điểm khởi đầu của đàm phán."],
 },
 {
  "slug": "48-nguyen-tac-quyen-luc", "title": "48 Nguyên tắc chủ chốt của quyền lực", "en": "The 48 Laws of Power",
  "author": "Robert Greene", "year": 1998, "color": "#9c27b0",
  "tagline": "Cái nhìn thực dụng về quyền lực trong lịch sử, đọc để hiểu nó chứ không nhất thiết để làm theo.",
  "intro": "Greene tổng hợp bài học từ lịch sử và văn học để phân tích cách quyền lực vận hành. Sách gây nhiều tranh cãi vì tư duy thực dụng, nhiều nguyên tắc có thể gây hại nếu áp dụng thiếu đạo đức. Cách đọc hữu ích: nhận ra các chiêu thức để tự bảo vệ, và dùng có chọn lọc.",
  "parts": [
   ("Nhóm 1. Giữ vị thế và hình ảnh (Luật 1 đến 12)", [
     ("Luật 1. Đừng làm lu mờ ông chủ", "Luôn để người trên có cảm giác họ giỏi hơn bạn."),
     ("Luật 2. Đừng quá tin bạn bè, hãy biết dùng kẻ thù", "Bạn bè dễ đố kỵ, kẻ thù từng được tha có thể trung thành hơn."),
     ("Luật 3. Che giấu ý định của mình", "Đừng để người khác biết bạn đang nhắm đến đâu."),
     ("Luật 4. Luôn nói ít hơn cần thiết", "Nói nhiều làm lộ điểm yếu, nói ít tạo vẻ bí ẩn."),
     ("Luật 5. Danh tiếng là tất cả", "Bảo vệ danh tiếng bằng mọi cách, vì nó là nền của quyền lực."),
     ("Luật 6. Thu hút sự chú ý bằng mọi giá", "Phải được nhìn thấy mới có ảnh hưởng."),
     ("Luật 7. Để người khác làm việc, bạn nhận công", "Tận dụng trí tuệ và công sức của người khác."),
     ("Luật 8. Khiến người ta tìm đến bạn", "Giữ thế chủ động bằng cách để họ đến với mình."),
     ("Luật 9. Thắng bằng hành động, không bằng tranh cãi", "Chứng minh bằng kết quả thay vì lời lẽ."),
     ("Luật 10. Tránh xa người bất hạnh", "Bất hạnh có thể lây lan, hãy chọn môi trường xung quanh cẩn thận."),
     ("Luật 11. Khiến người khác phụ thuộc vào bạn", "Có kỹ năng hay giá trị người khác cần thì bạn có tự do."),
     ("Luật 12. Dùng sự thành thật có chọn lọc để làm đối phương mất cảnh giác", "Một cử chỉ tốt đẹp đúng lúc có thể khiến người ta hạ phòng bị."),
   ]),
   ("Nhóm 2. Chiến lược trong tương tác (Luật 13 đến 24)", [
     ("Luật 13. Khi nhờ vả, hãy đánh vào lợi ích chứ không phải lòng thương", "Cho họ thấy điều họ được lợi."),
     ("Luật 14. Làm bạn nhưng thăm dò như gián điệp", "Thu thập thông tin trong những cuộc trò chuyện tưởng như vô hại."),
     ("Luật 15. Nghiền nát kẻ thù hoàn toàn", "Đừng để lại mầm mống trả thù."),
     ("Luật 16. Dùng sự vắng mặt để tăng danh giá", "Khan hiếm làm tăng giá trị."),
     ("Luật 17. Giữ người khác trong trạng thái sợ hãi bằng sự khó đoán", "Hành vi khó đoán tạo uy thế."),
     ("Luật 18. Đừng xây pháo đài để tự bảo vệ", "Cô lập khiến bạn dễ bị tổn thương hơn."),
     ("Luật 19. Biết rõ bạn đang đối mặt với ai", "Đừng xúc phạm nhầm người."),
     ("Luật 20. Đừng cam kết với ai", "Giữ thế độc lập, để người khác theo đuổi bạn."),
     ("Luật 21. Giả vờ khờ khạo để dụ kẻ khác", "Khiến họ nghĩ mình thông minh hơn bạn."),
     ("Luật 22. Dùng chiến thuật đầu hàng", "Chuyển yếu thế thành sức mạnh bằng cách lùi lại để tính toán."),
     ("Luật 23. Tập trung lực lượng", "Dồn sức vào một điểm thay vì dàn trải."),
     ("Luật 24. Đóng vai người hầu hoàn hảo", "Biết cách hành xử khéo léo trong triều đình."),
   ]),
   ("Nhóm 3. Kiểm soát cuộc chơi (Luật 25 đến 36)", [
     ("Luật 25. Tự tạo ra con người mới cho mình", "Chủ động định hình hình ảnh của bản thân."),
     ("Luật 26. Giữ tay mình sạch sẽ", "Để người khác chịu trách nhiệm cho những việc khó coi."),
     ("Luật 27. Chơi với nhu cầu tin tưởng vào điều gì đó của con người", "Tạo ra một niềm tin để thu hút người theo."),
     ("Luật 28. Hành động táo bạo", "Do dự làm tăng nguy cơ, táo bạo giúp che giấu sai sót."),
     ("Luật 29. Lập kế hoạch từ đầu đến cuối", "Nghĩ trước hậu quả, đừng để bị bất ngờ."),
     ("Luật 30. Làm cho thành tựu trông không tốn sức", "Che đi sự nỗ lực để tạo ấn tượng tài năng."),
     ("Luật 31. Kiểm soát các lựa chọn", "Đưa ra lựa chọn mà cái nào cũng có lợi cho bạn."),
     ("Luật 32. Chơi với ảo tưởng của con người", "Hiểu khao khát sâu xa của họ."),
     ("Luật 33. Phát hiện điểm yếu của mỗi người", "Ai cũng có một điểm yếu, một nỗi bất an."),
     ("Luật 34. Hành xử như một vị vua", "Đối xử với bản thân như người có giá trị, người khác sẽ làm theo."),
     ("Luật 35. Thành thạo nghệ thuật chọn thời điểm", "Biết lúc nào nên hành động, lúc nào nên chờ."),
     ("Luật 36. Coi thường những thứ bạn không có được", "Phớt lờ kẻ gây phiền toái để chúng mất sức mạnh."),
   ]),
   ("Nhóm 4. Duy trì và vận dụng quyền lực (Luật 37 đến 48)", [
     ("Luật 37. Tạo ra những màn trình diễn ngoạn mục", "Hình ảnh có sức mạnh hơn lời nói."),
     ("Luật 38. Nghĩ như bạn muốn nhưng hành xử như người khác", "Đừng khoe sự khác biệt không cần thiết."),
     ("Luật 39. Khuấy động nước để bắt cá", "Giữ bình tĩnh trong khi làm đối phương nổi nóng."),
     ("Luật 40. Coi thường bữa trưa miễn phí", "Điều gì miễn phí thường có cái giá ẩn."),
     ("Luật 41. Tránh bước vào đôi giày của vĩ nhân", "Hãy tạo bản sắc riêng thay vì sống trong cái bóng người đi trước."),
     ("Luật 42. Đánh kẻ chăn cừu, bầy cừu sẽ tản mác", "Xử lý nguồn gốc của rắc rối."),
     ("Luật 43. Tác động vào trái tim và tâm trí người khác", "Chinh phục cảm xúc mới giữ được lòng người."),
     ("Luật 44. Làm mất thế của đối thủ bằng cách phản chiếu", "Gương soi hành động của họ khiến họ lúng túng."),
     ("Luật 45. Rao giảng sự cần thiết của thay đổi, nhưng đừng đổi quá nhiều cùng lúc", "Thay đổi từ từ để tránh phản kháng."),
     ("Luật 46. Đừng tỏ ra quá hoàn hảo", "Sự hoàn hảo gây ghen tị, vài khuyết điểm nhỏ giúp bạn gần gũi hơn."),
     ("Luật 47. Đừng đi quá xa mục tiêu, hãy biết lúc dừng", "Chiến thắng dễ làm người ta mất cảnh giác."),
     ("Luật 48. Hãy linh hoạt, không có hình hài cố định", "Thích nghi để không trở thành mục tiêu."),
   ]),
  ],
  "takeaways": ["Đây là cuốn sách mô tả thực tế quyền lực, không phải cẩm nang đạo đức.", "Nhiều luật có tác dụng nhất khi bạn dùng chúng để nhận ra và phòng thủ trước người khác.", "Danh tiếng, thời điểm và khả năng kiểm soát cảm xúc là ba chủ đề lặp lại nhiều nhất."],
 },
 {
  "slug": "pre-suasion", "title": "Pre-Suasion", "en": "Pre-Suasion: A Revolutionary Way to Influence and Persuade",
  "author": "Robert Cialdini", "year": 2016, "color": "#f2a900",
  "tagline": "Thuyết phục thành công bắt đầu trước khi bạn nói thông điệp: nghệ thuật chuẩn bị tâm thế.",
  "intro": "Cialdini cho rằng điều xảy ra ngay trước khoảnh khắc đưa ra thông điệp có sức ảnh hưởng rất lớn. Hướng sự chú ý của người nghe vào một khái niệm nào đó, họ sẽ trở nên thuận lợi hơn với thông điệp phù hợp với khái niệm ấy.",
  "parts": [
   ("Phần 1. Nguyên lý nền tảng", [
     ("Chú ý là cánh cửa", "Cái gì đang chiếm sự chú ý của bạn lúc này sẽ được coi là quan trọng. Ai điều hướng chú ý, người đó điều hướng ảnh hưởng."),
     ("Những khoảnh khắc đặc biệt (Privileged moments)", "Có những lúc con người dễ tiếp nhận một thông điệp hơn. Hãy tạo ra khoảnh khắc ấy trước khi đưa yêu cầu."),
     ("Tập trung kéo theo sự đánh giá cao", "Điều gì được nhìn thấy nhiều hơn sẽ được cho là quan trọng hơn, nên hãy chọn đúng thứ để làm nổi bật."),
   ]),
   ("Phần 2. Các “đường dẫn” tới sự đồng thuận", [
     ("Tương hỗ (Reciprocity)", "Cho đi trước. Đã nhận thì người ta có xu hướng đáp lại."),
     ("Thiện cảm (Liking)", "Cho thấy điểm chung và cùng hợp tác để tạo cảm giác thân thuộc."),
     ("Chứng cứ xã hội (Social proof)", "Người ta nhìn vào hành vi của người khác để quyết định. Đưa ra ví dụ từ những người giống họ."),
     ("Uy tín (Authority)", "Thiết lập chuyên môn trước, thông qua cách giới thiệu hoặc sự đáng tin của bạn."),
     ("Khan hiếm (Scarcity)", "Cái gì ít đi thì được cho là giá trị hơn. Hãy nêu rõ điều gì sẽ mất."),
     ("Cam kết và nhất quán (Commitment/Consistency)", "Người ta muốn hành xử nhất quán với điều đã nói hoặc đã làm. Bắt đầu bằng cam kết nhỏ."),
   ]),
   ("Phần 3. Nguyên tắc thứ bảy: Hợp nhất (Unity)", [
     ("Chúng ta, không phải tôi", "Cảm giác cùng một nhóm, như cùng gia đình hay cùng quê hương, tạo ra ảnh hưởng mạnh. Nhấn mạnh danh tính chung."),
     ("Cùng hành động tạo ra hợp nhất", "Phối hợp nhịp nhàng, như hát, đi cùng nhau hay làm việc chung, làm tăng sự gắn kết."),
   ]),
   ("Phần 4. Vận dụng thực tế", [
     ("Sắp xếp bối cảnh", "Hình ảnh, từ ngữ, câu hỏi dẫn dắt và không gian đều có thể làm nền cho thông điệp. Ví dụ hỏi người ta có phải là người thích phiêu lưu không, trước khi giới thiệu sản phẩm mới."),
     ("Cẩn trọng với đạo đức", "Chỉ làm nổi bật những điểm thực sự có thật và phù hợp. Pre-suasion nên dùng để làm rõ giá trị, không phải đánh lừa."),
   ]),
  ],
  "takeaways": ["Đừng chỉ nghĩ nên nói gì, hãy nghĩ đến điều người ta đang chú ý trước khi bạn nói.", "Sáu nguyên tắc cũ cộng với Hợp nhất là bộ công cụ để thuyết phục.", "Tạo bối cảnh phù hợp thường quan trọng hơn thêm lập luận."],
 },
]

from extra import DEFENSE
from stories import STORIES
N_INFL = len(BOOKS)
BOOKS = BOOKS + DEFENSE

THEMES = [
 ("Hiểu và quan tâm đến người đối diện", "Đắc nhân tâm, The Like Switch và Never Split the Difference đều đặt người đối diện lên trước: lắng nghe, đồng cảm, làm họ thấy mình quan trọng. Chỉ khác ở cách thực hiện: Carnegie nhấn mạnh đạo đức, Schafer nhấn mạnh tín hiệu hành vi, Voss nhấn mạnh gọi tên cảm xúc."),
 ("Cảm xúc đi trước lý trí", "Carnegie, Voss và Cialdini cùng chỉ ra rằng quyết định của con người chủ yếu bị cảm xúc và bối cảnh chi phối. Lập luận hay không đủ nếu người nghe đang phòng thủ."),
 ("Tạo điểm chung và cảm giác thuộc về", "Mirroring của Schafer, Mirroring của Voss và nguyên tắc Hợp nhất của Cialdini đều dựa trên một điều: người ta tin và theo những ai giống mình."),
 ("Làm đối phương cảm thấy mình kiểm soát", "Carnegie khuyên để họ nghĩ ý tưởng là của họ. Voss dùng câu hỏi mở và chiến lược “Không”. Cả hai đều giúp người kia cảm thấy tự chủ."),
 ("Chuẩn bị trước và chọn thời điểm", "Cialdini dạy chuẩn bị bối cảnh trước thông điệp. Greene nói về thời điểm và kế hoạch. Voss khuyên chuẩn bị bảng chiến thuật."),
 ("Quyền lực và danh tiếng", "Greene nhìn quyền lực ở góc độ chiến lược và hình ảnh. Cialdini nói về uy tín. Carnegie nhấn mạnh danh tiếng tốt giúp người khác muốn sống xứng đáng."),
]

CSS = """
.story{background:#fff;border:1px solid var(--line);border-left:5px solid var(--c,var(--accent));border-radius:8px;padding:14px 18px;margin:16px 0}
.story h3{margin:0 0 6px;font-size:1.05rem}.story p{margin:6px 0}.story .les{color:var(--muted)}
:root{--bg:#faf8f5;--fg:#222;--muted:#666;--card:#fff;--line:#e8e2d9;--accent:#e07a5f}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--fg);line-height:1.75;font-size:17px}
a{color:inherit}
header.site{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:10}
header.site .in{max-width:960px;margin:auto;padding:14px 20px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px}
header.site .brand{font-weight:700;text-decoration:none;font-size:1.1rem}
header.site nav a{margin-left:16px;text-decoration:none;color:var(--muted);font-size:.95rem}
header.site nav a:hover{color:var(--fg)}
main{max-width:760px;margin:auto;padding:32px 20px 64px}
.hero{max-width:960px;margin:auto;padding:56px 20px 8px;text-align:center}
.hero h1{font-size:2.4rem;margin:0 0 12px}
.hero p{color:var(--muted);max-width:620px;margin:auto}
h2.sec{max-width:960px;margin:40px auto 0;padding:0 20px;font-size:1.3rem}
.grid{max-width:960px;margin:32px auto;padding:0 20px;display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:20px}
.card{display:block;background:var(--card);border:1px solid var(--line);border-top:6px solid var(--c);border-radius:10px;padding:20px;text-decoration:none;transition:transform .15s,box-shadow .15s}
.card:hover{transform:translateY(-3px);box-shadow:0 8px 20px rgba(0,0,0,.08)}
.card .n{color:var(--c);font-weight:700;font-size:.85rem}
.card h2{margin:4px 0 2px;font-size:1.25rem}
.card .a{color:var(--muted);font-size:.9rem;margin-bottom:8px}
.card p{margin:0;font-size:.95rem}
h1.title{font-size:2rem;margin:0}
.meta{color:var(--muted);font-size:.95rem;margin:4px 0 20px}
.lead{border-left:4px solid var(--c,var(--accent));padding:4px 0 4px 16px;font-size:1.05rem}
h2.part{margin-top:44px;padding-bottom:6px;border-bottom:2px solid var(--c,var(--accent))}
.item{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px;margin:12px 0}
.item h3{margin:0 0 4px;font-size:1.05rem}
.item p{margin:0;color:#333}
.take{background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px 24px;margin-top:40px}
.pager{display:flex;justify-content:space-between;margin-top:40px;gap:12px;flex-wrap:wrap}
.pager a{padding:10px 14px;border:1px solid var(--line);background:#fff;border-radius:8px;text-decoration:none;font-size:.95rem}
.toc{background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px 24px;margin:20px 0}
footer{text-align:center;color:var(--muted);font-size:.85rem;padding:24px 20px;border-top:1px solid var(--line)}
@media(max-width:600px){.hero h1{font-size:1.8rem}header.site nav a{margin-left:10px}}
"""

def e(s): return html.escape(s)

def page(title, body, root="", color="#e07a5f", desc=""):
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc or 'Tổng hợp kiến thức từ năm cuốn sách kinh điển về giao tiếp, thuyết phục, đàm phán và quyền lực.')}">
<link rel="stylesheet" href="{root}style.css">
</head>
<body style="--c:{color}">
<header class="site"><div class="in">
<a class="brand" href="{root}index.html">📚 {SITE}</a>
<nav><a href="{root}index.html#sach">Sách</a><a href="{root}cau-chuyen.html">Ví dụ</a><a href="{root}tong-hop.html">Tổng hợp</a></nav>
</div></header>
{body}
<footer>Bản tóm tắt và diễn giải bằng lời riêng, nhằm mục đích học tập. Hãy đọc sách gốc để hiểu đầy đủ.</footer>
</body></html>"""

def story_html(items):
    out = ""
    for t, sit, ap, les in items:
        out += f'<div class="story"><h3>{e(t)}</h3><p><strong>Tình huống.</strong> {e(sit)}</p><p><strong>Áp dụng.</strong> {e(ap)}</p><p class="les"><strong>Bài học.</strong> {e(les)}</p></div>\n'
    return out

def build():
    (OUT / "style.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("")

    # index
    def card(i, b):
        return f'<a class="card" style="--c:{b["color"]}" href="{b["slug"]}.html"><div class="n">Chương {i}</div><h2>{e(b["title"])}</h2><div class="a">{e(b["author"])} · {b["year"]}</div><p>{e(b["tagline"])}</p></a>\n'
    c1 = "".join(card(i, b) for i, b in enumerate(BOOKS[:N_INFL], 1))
    c2 = "".join(card(i, b) for i, b in enumerate(BOOKS[N_INFL:], N_INFL + 1))
    last = len(BOOKS) + 1
    body = f"""<section class="hero"><h1>{SITE}</h1>
<p>Tổng hợp những cuốn sách kinh điển về giao tiếp, thiện cảm, đàm phán, quyền lực và thuyết phục, cùng các cuốn về thao túng tâm lý và cách phòng tránh. Mỗi cuốn là một chương, kèm bài tổng hợp ở cuối.</p></section>
<h2 class="sec">Nghệ thuật ảnh hưởng và thuyết phục</h2>
<div class="grid" id="sach">{c1}</div>
<h2 class="sec">Thao túng tâm lý và cách phòng tránh</h2>
<div class="grid">{c2}</div>
<h2 class="sec">Tổng kết và ứng dụng</h2>
<div class="grid"><a class="card" style="--c:#2e7d32" href="cau-chuyen.html"><div class="n">Ví dụ</div><h2>Câu chuyện và ví dụ ứng dụng</h2><div class="a">Tình huống đời thường cho từng chương</div><p>Cách dùng kiến thức trong công việc, gia đình và các mối quan hệ.</p></a><a class="card" style="--c:#555" href="tong-hop.html"><div class="n">Chương {last}</div><h2>Tổng hợp xuyên suốt</h2><div class="a">So sánh và rút ra điểm chung</div><p>Các chủ đề lặp lại giữa năm cuốn sách và cách áp dụng vào đời sống.</p></a>
</div>"""
    (OUT / "index.html").write_text(page(SITE, body), encoding="utf-8")

    # book pages
    for i, b in enumerate(BOOKS):
        toc = "".join(f'<li><a href="#p{j}">{e(p[0])}</a></li>' for j, p in enumerate(b["parts"]))
        parts = ""
        for j, (pt, items) in enumerate(b["parts"]):
            parts += f'<h2 class="part" id="p{j}">{e(pt)}</h2>\n'
            for t, d in items:
                parts += f'<div class="item"><h3>{e(t)}</h3><p>{e(d)}</p></div>\n'
        take = "".join(f"<li>{e(t)}</li>" for t in b["takeaways"])
        prev = BOOKS[i-1] if i > 0 else None
        nxt = BOOKS[i+1] if i < len(BOOKS)-1 else None
        pager = '<div class="pager">'
        pager += f'<a href="{prev["slug"]}.html">← {e(prev["title"])}</a>' if prev else '<span></span>'
        pager += f'<a href="{nxt["slug"]}.html">{e(nxt["title"])} →</a>' if nxt else '<a href="tong-hop.html">Tổng hợp xuyên suốt →</a>'
        pager += "</div>"
        body = f"""<main>
<div class="meta">Chương {i+1}</div>
<h1 class="title">{e(b["title"])}</h1>
<div class="meta">{e(b["en"])}<br>Tác giả: {e(b["author"])} · {b["year"]}</div>
<p class="lead">{e(b["intro"])}</p>
<div class="toc"><strong>Mục lục</strong><ul>{toc}</ul></div>
{parts}
<h2 class="part" id="vi-du">Ví dụ ứng dụng</h2>
<p class="meta">Các tình huống dưới đây là hư cấu, chỉ để minh họa.</p>
{story_html(STORIES[b["slug"]])}
<h2 class="part">Điều cần nhớ</h2>
<div class="take"><ul>{take}</ul></div>
{pager}
</main>"""
        (OUT / f'{b["slug"]}.html').write_text(page(f'{b["title"]} | {SITE}', body, color=b["color"], desc=b["tagline"]), encoding="utf-8")

    sp = ""
    for i, b in enumerate(BOOKS, 1):
        sp += f'<h2 class="part" style="--c:{b["color"]}" id="{b["slug"]}">Chương {i}. <a href="{b["slug"]}.html">{e(b["title"])}</a></h2>\n{story_html(STORIES[b["slug"]])}'
    body = f"""<main>
<h1 class="title">Câu chuyện và ví dụ ứng dụng</h1>
<p class="lead">Mỗi chương có hai tình huống đời thường cho thấy cách dùng kiến thức trong sách. Các nhân vật và sự việc là hư cấu, chỉ để minh họa.</p>
{sp}
<div class="pager"><a href="index.html">← Trang chủ</a><a href="tong-hop.html">Tổng hợp →</a></div>
</main>"""
    (OUT / "cau-chuyen.html").write_text(page(f"Câu chuyện và ví dụ | {SITE}", body, color="#2e7d32"), encoding="utf-8")

    # synthesis
    th = "".join(f'<div class="item"><h3>{e(t)}</h3><p>{e(d)}</p></div>\n' for t, d in THEMES)
    cmp_rows = "".join(f'<li><a href="{b["slug"]}.html"><strong>{e(b["title"])}</strong></a>: {e(b["tagline"])}</li>' for b in BOOKS)
    dark = [
     ("Tạo thiện cảm quá nhanh, khen ngợi, giúp đỡ không ai nhờ", "Liên quan đến The Like Switch, Đắc nhân tâm và Pre-Suasion. Phòng tránh: Influence (tách người khỏi món giao dịch) và The Gift of Fear (cảnh giác với sự tử tế quá mức và việc giúp đỡ không ai nhờ)."),
     ("Gắn nhãn cảm xúc và đồng cảm chiến thuật", "Voss dùng để hiểu đối phương. Kẻ thao túng dùng để dò điểm yếu. Phòng tránh: In Sheep's Clothing (nhìn vào hành vi lặp lại, không chỉ lời nói)."),
     ("Tạo áp lực thời gian và khan hiếm", "Cialdini nêu rõ ở cả Pre-Suasion lẫn Influence. Phòng tránh: dừng lại, hạ nhiệt cảm xúc rồi mới quyết định."),
     ("Quyền lực, nạn nhân hóa và đổ lỗi", "Greene mô tả lý thuyết, Simon mô tả hành vi thực tế. Phòng tránh: biết điểm yếu của mình và đặt ranh giới."),
     ("Sợ hãi, nghĩa vụ, tội lỗi", "Emotional Blackmail gọi tên cơ chế FOG. Phòng tránh: tách yêu cầu khỏi cảm xúc, đồng cảm nhưng vẫn có thể từ chối."),
    ]
    dk = "".join(f'<div class="item"><h3>{e(t)}</h3><p>{e(d)}</p></div>\n' for t, d in dark)
    actions = [
     "Trong cuộc trò chuyện tiếp theo, hãy hỏi và lắng nghe nhiều hơn nói (Carnegie, Voss).",
     "Gọi tên cảm xúc của người đối diện trước khi bàn nội dung (Voss).",
     "Tìm một điểm chung thật sự trước khi đưa ra yêu cầu (Schafer, Cialdini).",
     "Chuẩn bị bối cảnh trước khi nói thông điệp quan trọng (Cialdini).",
     "Dùng “thế nào” và “cái gì” thay cho “tại sao” khi bất đồng (Voss).",
     "Đọc Greene để nhận ra chiêu thức của người khác, và tự hỏi trước khi dùng: nó có làm ai tổn hại không?",
     "Khi bị thúc ép quyết định ngay hoặc thấy sợ, có lỗi, mắc nợ, hãy dừng lại và hạ nhiệt trước khi trả lời (Influence, Emotional Blackmail).",
     "Tin trực giác khi một người quá tử tế hoặc không chịu nghe chữ “Không” (The Gift of Fear).",
    ]
    ac = "".join(f"<li>{e(a)}</li>" for a in actions)
    body = f"""<main>
<div class="meta">Chương {len(BOOKS)+1}</div>
<h1 class="title">Tổng hợp xuyên suốt</h1>
<p class="lead">Mười một cuốn sách chia hai nhóm: năm cuốn dạy cách tạo ảnh hưởng, sáu cuốn dạy cách nhận ra khi bạn bị thao túng.</p>
<h2 class="part">Mười một cuốn sách, mười một góc nhìn</h2>
<ul>{cmp_rows}</ul>
<h2 class="part">Các chủ đề chung</h2>
{th}
<h2 class="part">Khác biệt đáng chú ý</h2>
<div class="item"><p>Carnegie, Schafer và Voss hướng tới quan hệ hai bên cùng có lợi. Cialdini nằm ở giữa: cung cấp công cụ trung tính, nên đạo đức phụ thuộc người dùng. Greene thiên về chiến lược cá nhân và thường coi người khác là đối thủ, vì vậy nên đọc có phê phán.</p></div>
<h2 class="part">Mặt tối và cách phòng tránh</h2>
{dk}
<h2 class="part">Áp dụng ngay</h2>
<div class="take"><ul>{ac}</ul></div>
<div class="pager"><a href="{BOOKS[-1]["slug"]}.html">← {e(BOOKS[-1]["title"])}</a><a href="index.html">Về trang chủ</a></div>
</main>"""
    (OUT / "tong-hop.html").write_text(page(f"Tổng hợp | {SITE}", body, color="#555"), encoding="utf-8")

if __name__ == "__main__":
    build()
    print("OK")
