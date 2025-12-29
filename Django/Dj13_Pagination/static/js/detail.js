$(function() {
    // 글 [삭제] 버튼
    $("#btnDel").click(function() {
        confirm("삭제하시겠습니까?") && $("form[name='frmDelete']").submit();
    });
})